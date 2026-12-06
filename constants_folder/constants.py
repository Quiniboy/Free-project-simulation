import numpy as np


# constants

GRAVITATIONAL_VELOCITY = 9.81               #gravitational velocity of earth [m/s^2]
LENGHT = 20.0                               #distance the cilinder roles [m]
MASS = 20                                   #mass of the cilinder with a hole [kg]
RADIUS_CILINDER =  1                        #radius of the cilinder without a hole [m]
RADIUS_HOLE =   0.5                         #radius of the hole taken out of the cilinder [m]
OFFSET_2 = 0.1                              #the distance between the rotation axis and the middle of the hole [m]
ADDED_MASS = 15                             #the mass that is added in the hole [kg]

#np array can have as many angles as you want
#it has to be in radians to work
ANGLE_SLOPE = np.array([np.deg2rad(20), np.deg2rad(30), np.deg2rad(40), np.deg2rad(50), np.deg2rad(60), np.deg2rad(3)])


#variables
t0 = 0                              #initial time [s]
v0 = 0                              #initial velocity [m/s]
x0 = 0                              #initial position [m]
phi0 = -1 * 0.5 * np.pi             #initial angle [rad]
omega0 = 0                          #initial angular velocity = [rad/s]
v_cm0 = 0                           #initial velocity of the center of mass [m/s]
dt = 1e-4                           #time increments [s]
end_time = 15                       #time the ball rolls [s]





