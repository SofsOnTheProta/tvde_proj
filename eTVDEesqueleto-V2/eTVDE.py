

def update(nextPeriod, driversFileName, vehiclesFileName, servicesFileName, reservationsFileName):
    """
    Obtains the planning and updating for a period of activity.

    Requires: 
    <to be completed by students>
        
    Ensures:
    writing of .txt files D, V and S containing, respectively, the updated 
    lists of drivers, vehicles and services for the period nextPeriod 
    according to the requirements in "enunciado";
    the names of files D, V and S are formed from the strings 
    driversFileName, vehiclesFileName, servicesFileName by the replacing 
    the time period endings of the later by nextPeriod.
    """

    # Read input files
    drivers = getInfo.readDriversFile(driversFileName)
    vehicles = getInfo.readVehiclesFile(vehiclesFileName)
    services = getInfo.readServicesFile(servicesFileName)
    reservations = getInfo.readReservationsFile(reservationsFileName)

    waiting4ServicesList = getInfo.waiting4ServicesList(drivers, vehicles, services)
    waiting4VehiclesList = getInfo.waiting4VehiclesList(waiting4ServicesList, drivers)

    # Update files
    services = planning.updateServices(vehicles, reservations, waiting4ServicesList, waiting4VehiclesList)
    drivers = planning.updateDrivers(services, drivers)
    vehicles = planning.updateVehicles(services, vehicles)

    # Write updated files
    #  	to completed by students:
    #   ...



inputArgs = sys.argv
update(inputArgs[1:5])



