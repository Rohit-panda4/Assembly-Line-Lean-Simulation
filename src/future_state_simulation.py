
# src/future_state_simulation.py
import simpy
import random
import pandas as pd

class PCBAssemblyLine:
    def __init__(self, env):
        self.env = env
        
        # Resources
        self.smt_machine = simpy.Resource(env, capacity=1)
        self.reflow_oven = simpy.Resource(env, capacity=1)
        self.inspector = simpy.Resource(env, capacity=1)
        self.rework_station = simpy.Resource(env, capacity=1)
        self.test_machine = simpy.Resource(env, capacity=1)
        self.packing_station = simpy.Resource(env, capacity=1)

        # WIP Limit (Kanban)
        self.wip_limit = simpy.Container(env, capacity=15, init=15)
        
        # Buffers for batching
        self.reflow_buffer = []
        self.packing_buffer = []
        
        # Metrics
        self.metrics = []
        
        # --- FUTURE STATE PARAMETERS ---
        self.cycle_times = {
            'smt': 45,
            'reflow': 60,
            'inspection': 45,  # Automated inspection
            'rework': 180,
            'test': 90,
            'packing': 30
        }
        self.uptimes = {
            'smt': 0.95,
            'reflow': 0.92, # Improved
            'test': 0.95   # Improved
        }
        self.reflow_batch_size = 3
        self.packing_batch_size = 5
        self.defect_rate = 0.01

    def machine_uptime_check(self, machine_name):
        return random.random() < self.uptimes.get(machine_name, 1.0)

    def process_unit(self, unit_id):
        yield self.wip_limit.get(1)
        
        start_time = self.env.now
        value_added_time = 0
        waiting_time = 0
        defect_occurred = False
        rework_time = 0
        
        # SMT
        arrival_smt = self.env.now
        with self.smt_machine.request() as req:
            yield req
            waiting_time += self.env.now - arrival_smt
            if self.machine_uptime_check('smt'):
                process_time = random.gauss(self.cycle_times['smt'], 5)
                yield self.env.timeout(process_time)
                value_added_time += process_time

        # Reflow (Batch)
        self.reflow_buffer.append(unit_id)
        if len(self.reflow_buffer) >= self.reflow_batch_size:
            arrival_reflow = self.env.now
            with self.reflow_oven.request() as req:
                yield req
                waiting_time += self.env.now - arrival_reflow
                if self.machine_uptime_check('reflow'):
                    process_time = random.gauss(self.cycle_times['reflow'], 8)
                    yield self.env.timeout(process_time)
                    value_added_time += process_time
            self.reflow_buffer = []

        # Inspection
        arrival_inspection = self.env.now
        with self.inspector.request() as req:
            yield req
            waiting_time += self.env.now - arrival_inspection
            process_time = random.gauss(self.cycle_times['inspection'], 7)
            yield self.env.timeout(process_time)
            value_added_time += process_time
            if random.random() < self.defect_rate:
                defect_occurred = True

        # Rework
        if defect_occurred:
            arrival_rework = self.env.now
            with self.rework_station.request() as req:
                yield req
                waiting_time += self.env.now - arrival_rework
                process_time = random.gauss(self.cycle_times['rework'], 20)
                yield self.env.timeout(process_time)
                rework_time = process_time

        # Test
        arrival_test = self.env.now
        with self.test_machine.request() as req:
            yield req
            waiting_time += self.env.now - arrival_test
            if self.machine_uptime_check('test'):
                process_time = random.gauss(self.cycle_times['test'], 10)
                yield self.env.timeout(process_time)
                value_added_time += process_time

        # Packing (Batch)
        self.packing_buffer.append(unit_id)
        if len(self.packing_buffer) >= self.packing_batch_size:
            arrival_packing = self.env.now
            with self.packing_station.request() as req:
                yield req
                waiting_time += self.env.now - arrival_packing
                process_time = random.gauss(self.cycle_times['packing'], 3)
                yield self.env.timeout(process_time)
                value_added_time += process_time
            self.packing_buffer = []

        end_time = self.env.now
        self.metrics.append({
            'unit_id': unit_id,
            'start_time': start_time,
            'end_time': end_time,
            'lead_time': end_time - start_time,
            'value_added_time': value_added_time,
            'waiting_time': waiting_time,
            'defect_occurred': defect_occurred,
            'rework_time': rework_time
        })
        yield self.wip_limit.put(1)

def unit_generator(env, line, num_units, arrival_rate):
    for i in range(num_units):
        env.process(line.process_unit(i))
        yield env.timeout(random.expovariate(1.0 / arrival_rate))

def run_future_state_simulation():
    print("🏭 Running FUTURE STATE Simulation...")
    env = simpy.Environment()
    line = PCBAssemblyLine(env)
    
    NUM_UNITS = 500
    INTERARRIVAL_TIME = 40

    env.process(unit_generator(env, line, NUM_UNITS, INTERARRIVAL_TIME))
    env.run()

    df = pd.DataFrame(line.metrics)
    df.to_csv('data/future_state_results.csv', index=False)
    
    print(f"✅ Simulation complete. Processed {len(df)} units")
    print("\n📊 FUTURE STATE METRICS:")
    if not df.empty:
        print(f"Average Lead Time: {df['lead_time'].mean():.1f} seconds ({df['lead_time'].mean()/60:.1f} min)")
        print(f"Average Value-Added Time: {df['value_added_time'].mean():.1f} seconds")
        print(f"Average Waiting Time: {df['waiting_time'].mean():.1f} seconds")
        print(f"Value-Added Ratio: {(df['value_added_time'].mean() / df['lead_time'].mean() * 100):.1f}%" if df['lead_time'].mean() else "N/A")
        print(f"Defect Rate: {df['defect_occurred'].sum() / len(df) * 100:.1f}%")
        print(f"Throughput: {len(df) / (env.now / 3600):.1f} units/hour")

if __name__ == "__main__":
    run_future_state_simulation()
