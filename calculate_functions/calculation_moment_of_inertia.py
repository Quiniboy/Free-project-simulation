from calculate_functions.calculation_mass_offset import calculate_mass_old_mass_hole
from constants_folder.constants import *

#funtion to calculate the moment of inertia of the cilinder with a hole
def calucate_moment_of_inertia(mass_with_hole:float, radius_cilinder:float, radius_hole:float, offset_1:float, offset_2:np.ndarray, mass_added:float):

    '''
    Returns:
        moment of inertia:
            the moment of inertia of the cilinder with hole and added mass.

    mass_old: the mass of the cilinder without a hole [kg] \\
    radius_cilinder: the radius of the complete cilinder [m] \\
    radius_hole: the radius of the hole we made in the cilinder [m] \\
    offset_1: the distance between the center of mass and the rotation axis [m] \\
    offset_2: the distance between the center of the cut out hole and the rotation axis [m]\\
    mass_added: the mass of the weight that has been added to the hole [kg]
    '''

    #calculating the mass of the new cilinder with hole and mass of the hole
    mass_old, mass_hole = calculate_mass_old_mass_hole(mass_with_hole, radius_cilinder, radius_hole)

    #calculating the moment of inertia of the old cilinder, the hole of the cilinder and the added mass
    moment_of_inertia_old_cilinder = 0.5 * mass_old * (radius_cilinder) ** 2
    moment_of_inertia_hole = 0.5 * mass_hole * (radius_hole) ** 2 + mass_hole * (offset_2) ** 2
    moment_of_inertia_added_weight = 0.5 * mass_added * (radius_hole) ** 2 + mass_added * (offset_2) ** 2

    #calculating the moment of inertia of the new cilinder looking at it from the rotation axis
    moment_of_inertia = moment_of_inertia_old_cilinder - moment_of_inertia_hole + moment_of_inertia_added_weight

    #Sanders formula to test our energy / compare the calculated moment of inertia from our formula
    #moment_of_inertia_sander = 0.5 * mass_with_hole * (radius_cilinder ** 2 + radius_hole ** 2 - (2 * offset_2 ** 2 * radius_hole ** 2) / (radius_cilinder ** 2 - radius_hole ** 2)) + 0.5 * mass_added * (radius_hole ** 2 + 2 * offset_2 ** 2) 

    return moment_of_inertia