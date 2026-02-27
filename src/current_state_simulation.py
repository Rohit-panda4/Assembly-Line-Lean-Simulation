# src/current_state_simulation.py
import simpy
import random
import pandas as pd
import numpy as np
from datetime import datetime

class PCBAssemblyLine:
    def __init__(self, env):
        self.env = env
        
        # Resources (machines/stations)
        self.smt_machine = simpy.Resource(env, capacity=1)
        self.reflow_oven = simpy.Resource(env, capacity=1)
        self.inspector = simpy.Resource(env, capacity=1)
        self.rework_station = simpy.Resource(env, capacity=1)
        self.test_machine = simpy.Resource(env, capacity=1)
        self.packing_station = simpy.Resource(env, capacity=1)
        
        # Buffers for batching
        self.reflow_buffer = []
        self.packing_buffer = []
        
        # Metrics tracking
        self.metrics = {
            'unit_id': [],
            'start_time': [],
            'end_time': [],
            'lead_time': [],
            'value_added_time': [],
            'waiting_time': [],
            'defect_occurred': [],
            'rework_time': []
        }
        
        # Station cycle times (seconds)
        self.cycle_times = {
            'smt': 45,
            'reflow': 60,
            'inspection': 120,
            'rework': 180,
            'test': 90,
            'packing': 30
        }
        
        # Uptimes (reliability)
        self.uptimes = {
            'smt': 0.95,
            'reflow': 0.90,
            'test': 0.85
        }
        
        # Batch sizes
        self.reflow_batch_size = 10
        self.packing_batch_size = 20
        
        # Quality parameters
        self.defect_rate = 0.05  # 5% defect rate
        
    def machine_uptime_check(self, machine_name):
        """Simulate machine breakdowns"""
        return random.random() < self.uptimes.get(machine_name, 1.0)
    
    def process_unit(self, unit_id):
        """Simulate one PCB going through the line"""
        start_time = self.env.now
        value_added_time = 0
        waiting_time = 0
        defect_occurred = False
        rework_time = 0
        
        # Station 1: SMT Component Placement
        arrival_time = self.env.now
        with self.smt_machine.request() as request:
            yield request
            waiting_time += (self.env.now - arrival_time)
            
            if self.machine_uptime_check('smt'):
                process_time = random.gauss(self.cycle_times['smt'], 5)
                yield self.env.timeout(process_time)
                value_added_time += process_time
        
        # Station 2: Reflow Soldering (BATCH PROCESSING)
        self.reflow_buffer.append(unit_id)
        
        if len(self.reflow_buffer) >= self.reflow_batch_size:
            batch = self.reflow_buffer[:self.reflow_batch_size]
            self.reflow_buffer = self.reflow_buffer[self.reflow_batch_size:]
            
            arrival_time = self.env.now
            with self.reflow_oven.request() as request:
                yield request
                waiting_time += (self.env.now - arrival_time)
                
                if self.machine_uptime_check('reflow'):
                    process_time = random.gauss(self.cycle_times['reflow'], 8)
                    yield self.env.timeout(process_time)
                    value_added_time += process_time
        else:
            # Wait for batch to complete
            wait_start = self.env.now
            yield self.env.timeout(50)  # Average batch wait
            waiting_time += (self.env.now - wait_start)
        
        # Station 3: Manual Inspection (BOTTLENECK)
        arrival_time = self.env.now
        with self.inspector.request() as request:
            yield request
            waiting_time += (self.env.now - arrival_time)
            
            process_time = random.gauss(self.cycle_times['inspection'], 15)
            yield self.env.timeout(process_time)
            value_added_time += process_time
            
            # Quality check
            if random.random() < self.defect_rate:
                defect_occurred = True
        
        # Station 4: Rework (if defect found)
        if defect_occurred:
            arrival_time = self.env.now
            with self.rework_station.request() as request:
                yield request
                waiting_time += (self.env.now - arrival_time)
                
                process_time = random.gauss(self.cycle_times['rework'], 20)
                yield self.env.timeout(process_time)
                rework_time = process_time
                value_added_time += process_time
        
        # Station 5: Functional Test
        arrival_time = self.env.now
        with self.test_machine.request() as request:
            yield request
            waiting_time += (self.env.now - arrival_time)
            
            if self.machine_uptime_check('test'):
                process_time = random.gauss(self.cycle_times['test'], 10)
                yield self.env.timeout(process_time)
                value_added_time += process_time
        
        # Station 6: Packing (BATCH PROCESSING)
        self.packing_buffer.append(unit_id)
        
        if len(self.packing_buffer) >= self.packing_batch_size:
            batch = self.packing_buffer[:self.packing_batch_size]
            self.packing_buffer = self.packing_buffer[self.packing_batch_size:]
            
            arrival_time = self.env.now
            with self.packing_station.request() as request:
                yield request
                waiting_time += (self.env.now - arrival_time)
                
                process_time = random.gauss(self.cycle_times['packing'], 3)
                yield self.env.timeout(process_time)
                value_added_time += process_time
        else:
            wait_start = self.env.now
            yield self.env.timeout(30)  # Average batch wait
            waiting_time += (self.env.now - wait_start)
        
        end_time = self.env.now
        lead_time = end_time - start_time
        
        # Record metrics
        self.metrics['unit_id'].append(unit_id)
        self.metrics['start_time'].append(start_time)
        self.metrics['end_time'].append(end_time)
        self.metrics['lead_time'].append(lead_time)
        self.metrics['value_added_time'].append(value_added_time)
        self.metrics['waiting_time'].append(waiting_time)
        self.metrics['defect_occurred'].append(defect_occurred)
        self.metrics['rework_time'].append(rework_time)

def unit_generator(env, assembly_line, num_units, interarrival_time):
    """Generate units arriving at the line"""
    for i in range(num_units):
        env.process(assembly_line.process_unit(i))
        yield env.timeout(random.expovariate(1.0/interarrival_time))

# Run Simulation
def run_current_state_simulation():
    print("🏭 Running CURRENT STATE Simulation...")
    
    env = simpy.Environment()
    assembly_line = PCBAssemblyLine(env)
    
    # Simulation parameters
    NUM_UNITS = 500  # Number of PCBs to simulate
    INTERARRIVAL_TIME = 40  # Seconds between unit arrivals (demand rate)
    
    env.process(unit_generator(env, assembly_line, NUM_UNITS, INTERARRIVAL_TIME))
    env.run()
    
    # Save results
    df = pd.DataFrame(assembly_line.metrics)
    df.to_csv('data/current_state_results.csv', index=False)
    
    print(f"✅ Simulation complete. Processed {len(df)} units")
    print(f"\n📊 CURRENT STATE METRICS:")
    print(f"Average Lead Time: {df['lead_time'].mean():.1f} seconds ({df['lead_time'].mean()/60:.1f} min)")
    print(f"Average Value-Added Time: {df['value_added_time'].mean():.1f} seconds")
    print(f"Average Waiting Time: {df['waiting_time'].mean():.1f} seconds")
    print(f"Value-Added Ratio: {(df['value_added_time'].mean()/df['lead_time'].mean()*100):.1f}%")
    print(f"Defect Rate: {df['defect_occurred'].sum()/len(df)*100:.1f}%")
    print(f"Throughput: {len(df)/(df['end_time'].max()/3600):.1f} units/hour")
    
    return df

if __name__ == "__main__":
    run_current_state_simulation()
