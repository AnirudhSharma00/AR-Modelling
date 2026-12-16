import numpy as np

#Simulation paramters
duration = 4

fps = 30

number_of_samples = 1 + int(duration * fps)

#calculate time f
time_values = np.linspace(
    0.0,
    duration,
    number_of_samples
)

Temporal_Info = {
    "Description" : "Handles time related data of the simulation",
    "Time" : time_values,
    "FPS" : fps,
    "Duration" : duration,
    "Playback_Speed" : 1.0
}
