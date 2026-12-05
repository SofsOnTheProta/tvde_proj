#2026-2027 Programacao 1  
#Grupo 137
#67968 Flávia Martins
#62212 Inês Oliveira
#65883 Laura de Sousa Faustino
#64108 Sofia Pedro Marques

import sys

import getInfo
import planning
import outputStatus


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

    # Read the period and day from an input header
    with open(driversFileName, "r") as inFile:
        allContent = inFile.readlines()
    day = allContent[3].strip()

    header = (
        "Company:\n"
        "Percurso Fenomenal Lda\n"
        "Day:\n"
        + day
        + "\nPeriod:\n"
        + nextPeriod[:2] + "h00 - " + nextPeriod[3:] + "h00"
    )

    def replacePeriod(fileName):
        baseName = fileName.rsplit("\\", 1)[-1].rsplit("/", 1)[-1]
        oldPeriod = baseName.rsplit(".", 1)[0][-5:]
        return baseName.replace(oldPeriod, nextPeriod)

    driversOutputName = replacePeriod(driversFileName)
    vehiclesOutputName = replacePeriod(vehiclesFileName)
    servicesOutputName = replacePeriod(servicesFileName)

    outputStatus.writeDriversFile(drivers, driversOutputName, header)
    outputStatus.writeVehiclesFile(vehicles, vehiclesOutputName, header)
    outputStatus.writeServicesFile(services, servicesOutputName, header)



if __name__ == "__main__":
    inputArgs = sys.argv
    update(*inputArgs[1:6])



