import h5py

from info import Info
from temporal_info import Temporal_Info
from rigid_body_info import Rigid_Bodies

def write_info(file, Info):

    #create main info group
    info_group = file.create_group("Info")

    #populate the data under info
    for key, value in Info.items():

        if not isinstance(value, dict):

            info_group.attrs[key] = value

    #create subgroup for units
    units_group = info_group.create_group("Units")

    #populate the units sub folder
    for key, value in Info["Units"].items():

        units_group.attrs[key] = value

    #create subgrroup for coordinate system
    coord_group = info_group.create_group(
        "Coordinate_System"
    )

    for key, value in Info["Coordinate_System"].items():

        coord_group.attrs[key] = value

def write_temporal_info(file, Temporal_Info):

    # Create main temporal group
    temporal_group = file.create_group("Temporal_Info")

    # Write temporal data
    for key, value in Temporal_Info.items():

        if key == "Time":

            #Handled specially as time is an array so each data is writen inside a subfolder with same name
            temporal_group.create_dataset(
                key,
                data=value,
                dtype="float64"
            )

        else:

            temporal_group.attrs[key] = value

def write_rigid_bodies(file, rigid_bodies):

    #create main group
    rigid_bodies = file.create_group("Rigid_Bodies")

    for key, value in Rigid_Bodies.items():

        if not isinstance(value, dict):

            rigid_bodies.attrs[key] = value

        else:
            #create body groups for indv bodies
            body_groups = rigid_bodies.create_group(key)

            for prop_name, prop_value in value.items():

                if prop_value is None:
                    continue
                
                 # Store scalar properties as attributes
                if prop_name in ("Name", "Mass", "Description"):

                    body_groups.attrs[prop_name] = prop_value

                # Store numerical arrays as datasets
                else:

                    body_groups.create_dataset(
                        prop_name,
                        data=prop_value,
                        dtype="float64"
                    )

if __name__ == "__main__":

    with h5py.File("SimulationData.h5", "w") as file:

        #Add general Info
        write_info(file, Info)

        #Add temporal Info
        write_temporal_info(file, Temporal_Info)

        #Add Rigid Body Data
        write_rigid_bodies(file, Rigid_Bodies)

    print("HDF5 file written successfully")
