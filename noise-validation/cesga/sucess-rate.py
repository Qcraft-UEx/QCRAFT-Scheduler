import os
import ast
import pandas as pd

individual_folder = "individual/"
scheduler_folder = "scheduler/"

folders = [individual_folder, scheduler_folder]

total_sucess_rate = []

total_correct_outcomes = []

for folder in folders:#Same circuits on both
    ideal = {}
    qc = {}
    sucess_rate = {}
    correct_outcomes = 0

    for filename in os.listdir(folder + "ideal_results"):
        with open(folder + "ideal_results/" + filename, "r") as f:
            ideal[filename] = ast.literal_eval(f.read())

    for filename in os.listdir(folder + "qmio_results"):
        with open(folder + "qmio_results/" + filename, "r") as f:
            qc[filename] = ast.literal_eval(f.read())

    for elem in ideal: #for each circuit
        ideal_distribution = ideal[elem]
        qc_distribution = qc[elem]
        sucess_rate_circuit = 0
        #to calculate the success rate -> get all keys that are in the qc, then add the values. Finally divide by values of ideal of that keys (which are always 10000)
        for key in qc_distribution:
            if key in ideal_distribution:
                sucess_rate_circuit += qc_distribution[key]
        sucess_rate[elem] = sucess_rate_circuit/10000
        correct_outcomes += sucess_rate_circuit

    total_sucess_rate.append(sucess_rate)
    total_correct_outcomes.append(correct_outcomes)

total_succes_rate_individual = sum(total_sucess_rate[0].values())/len(total_sucess_rate[0])
total_succes_rate_scheduler = sum(total_sucess_rate[1].values())/len(total_sucess_rate[1])
print('Individual success rate: ', total_succes_rate_individual*100, '%  *')  #Correct outcomes / total shots
print('Scheduler success rate: ', total_succes_rate_scheduler*100, '%  *')  #Correct outcomes / total shots
print('Individual correct outcomes: ', total_correct_outcomes[0])
print('Scheduler correct outcomes: ', total_correct_outcomes[1])

df = pd.read_excel("power_data.xlsx")
df["Fecha"] = pd.to_datetime(df["Fecha"])
df = df.sort_values(by="Fecha")
df = df.set_index("Fecha").sort_index()

individual_start_time = "03/02/2026 12:00:00"
individual_end_time = "03/02/2026 12:11:28"
scheduler_start_time = "03/02/2026 13:00:00"
scheduler_end_time = "03/02/2026 13:05:07"

individual_df = df.loc[individual_start_time : individual_end_time].copy()
scheduler_df = df.loc[scheduler_start_time : scheduler_end_time].copy()

#Calculate time differences between consecutive readings (in hours)
individual_df['time_diff_hours'] = individual_df.index.to_series().diff().dt.total_seconds() / 3600
scheduler_df['time_diff_hours'] = scheduler_df.index.to_series().diff().dt.total_seconds() / 3600

#Calculate energy for each interval: Energy (kWh) = Power (kW) * Time (h)
individual_df['energy_kwh'] = individual_df['Valor Original'] * individual_df['time_diff_hours']
scheduler_df['energy_kwh'] = scheduler_df['Valor Original'] * scheduler_df['time_diff_hours']

#Calculate total energy consumed (in kWh)
total_energy_individual = individual_df['energy_kwh'].sum()  #kWh
total_energy_scheduler = scheduler_df['energy_kwh'].sum()  #kWh

energy_individual = total_energy_individual
energy_scheduler = total_energy_scheduler

print('Individual energy usage: ', energy_individual, 'kWh   *') #Same machine and same measurent method. It's energy consumption of the quantum computing infrastructure
print('Scheduler energy usage: ', energy_scheduler, 'kWh   *') #Same machine and same measurent method. It's energy consumption of the quantum computing infrastructure

shots_per_circuit = 10000

efficiency = []

EE_individual = total_correct_outcomes[0] / energy_individual
EE_scheduler = total_correct_outcomes[1] / energy_scheduler
    
efficiency.append(EE_individual)
efficiency.append(EE_scheduler)

print('Individual EE: ', EE_individual, 'correct outcomes per kWh')
print('Scheduler EE: ', EE_scheduler, 'correct outcomes per kWh')

weighted_ee_individual = total_succes_rate_individual * EE_individual
weighted_ee_scheduler = total_succes_rate_scheduler * EE_scheduler

print('Individual weighted EE: ', weighted_ee_individual)
print('Scheduler weighted EE: ', weighted_ee_scheduler)

QE_individual = total_correct_outcomes[0] / (energy_individual * len(total_sucess_rate[0])*10000) #Correct outcomes / (energy used * total shots)
QE_scheduler = total_correct_outcomes[1] / (energy_scheduler * len(total_sucess_rate[1])*10000) #Correct outcomes / (energy used * total shots)

print('Individual QE: ', QE_individual, "   *") #Net benefit in kWh^-1
print('Scheduler QE: ', QE_scheduler, "   *") #Net benefit in kWh^-1, the scheduler produces more correct outputs per kWh per shot, despite lower raw fidelity
