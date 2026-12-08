import                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           subprocess
import random
practice =[r"C:\Program Files\PsychoPy2023\python.exe", r'/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment 2/practice/practice.py'] 
tasks = [
     [r"C:\Program Files\PsychoPy2023\python.exe", r'/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment 2/set_size_2_maintenance_block_1/Experiment2_SetSize_2_Block_1.py'], 
     [r"C:\Program Files\PsychoPy2023\python.exe", r'/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment 2/set_size_2_maintenance_block_2/Experiment2_SetSize_2_Block_2.py'], 
     [r"C:\Program Files\PsychoPy2023\python.exe", r'/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment 2/set_size_2_maintenance_block_3/Experiment2_SetSize_2_Block_3.py'], 
     [r"C:\Program Files\PsychoPy2023\python.exe", r'/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment 2/set_size_2_maintenance_block_4/Experiment2_SetSize_2_Block_4.py'], 
     [r"C:\Program Files\PsychoPy2023\python.exe", r'/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment 2/set_size_3_maintenance_block_1/Experiment2_SetSize_3_Block_1.py'], 
     [r"C:\Program Files\PsychoPy2023\python.exe", r'/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment 2/set_size_3_maintenance_block_2/Experiment2_SetSize_3_Block_2.py'], 
     [r"C:\Program Files\PsychoPy2023\python.exe", r'/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment 2/set_size_3_maintenance_block_3/Experiment2_SetSize_3_Block_3.py'], 
     [r"C:\Program Files\PsychoPy2023\python.exe", r'/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment 2/set_size_3_maintenance_block_4/Experiment2_SetSize_3_Block_4.py'], 
     [r"C:\Program Files\PsychoPy2023\python.exe", r'/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment 2/set_size_4_maintenance_block_1/Experiment2_SetSize_4_Block_1.py'], 
     [r"C:\Program Files\PsychoPy2023\python.exe", r'/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment 2/set_size_4_maintenance_block_2/Experiment2_SetSize_4_Block_2.py'], 
     [r"C:\Program Files\PsychoPy2023\python.exe", r'/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment 2/set_size_4_maintenance_block_3/Experiment2_SetSize_4_Block_3.py'], 
     [r"C:\Program Files\PsychoPy2023\python.exe", r'/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment 2/set_size_4_maintenance_block_4/Experiment2_SetSize_4_Block_4.py'],
    ]
    

subprocess.run(practice)

# Shuffle the list of tasks
random.shuffle(tasks)

# Run the tasks in random order
for task in tasks:
    subprocess.run(task)
    
 
print("tasks finished \n" "thankyou for your participation")
