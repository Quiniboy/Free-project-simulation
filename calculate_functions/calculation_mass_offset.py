import numpy as np

#function to calculate the mass of the hole that is cut out
def calculate_mass_old_mass_hole(mass_with_hole:float, radius_cilinder:float, radius_hole:float):

    '''
    Returns:
        mass_old, mass_hole: mass before the hole was taken out, mass of the hole that is taken out.

    mass_old: the mass of the cilinder without a hole [kg] \\
    radius_cilinder: the radius of the complete cilinder [m] \\
    radius_hole: the radius of the hole we made in the cilinder [m]
    '''

    #calculating the mass of before was taken out (if that hole had the same density)
    mass_old = (radius_cilinder ** 2) / (radius_cilinder ** 2 - radius_hole ** 2) * mass_with_hole

    #calculating the mass of the taken out hole
    mass_hole = (radius_hole / radius_cilinder) ** 2 * mass_old
    return mass_old, mass_hole

#calculating the distance between the center of mass and the rotation axis
def calculating_offset_1(offset_2:np.ndarray, mass_with_hole:float, radius_cilinder:float, radius_hole:float, mass_added:float):
    
    '''
    Returns:
        offset_1:
            the distance between the center of mass and the rotaticn axis
    
    offset_2: the distance between the center of the cut out hole and the rotation axis [m]\\
    mass_old: the mass of the cilinder without a hole [kg] \\
    radius_cilinder: the radius of the complete cilinder [m] \\
    radius_hole: the radius of the hole we made in the cilinder [m]\\
    mass_added: the mass of the weight that has been added to the hole [kg] 
    '''

    #calling the calculate_mass_function
    mass_old, mass_hole = calculate_mass_old_mass_hole(mass_with_hole, radius_cilinder, radius_hole)
    mass_without_weight = mass_old - mass_hole

    #calculating the distance between the center of mass, without the added mass taken into account, and the rotation axis
    offset_1_without_added_mass = abs((-1 * mass_hole * offset_2) / (mass_old + -1 * mass_hole))

    #calculating the distance between the center of mass with, the added mass taken into account, and the rotation axis
    offset_1 = abs(offset_1_without_added_mass - (mass_added * (offset_2 + offset_1_without_added_mass)) / (mass_without_weight + mass_added))

    return offset_1