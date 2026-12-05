
def timeToMinutes(time):
    hours = int(time[:2])
    minutes = int(time[3:])
    return hours * 60 + minutes

def minutesToTime(minutes):
    hours = minutes // 60
    mins = minutes % 60
    return str(hours).zfill(2) + "h" + str(mins).zfill(2)

def getServiceStatus(kms, autonomy, kmsUsed, accumulatedTime, startTime, endTime):
    remainingAutonomy = int(autonomy) - int(kmsUsed) - int(kms)

    accumulatedMinutes = timeToMinutes(accumulatedTime)
    serviceDuration = timeToMinutes(endTime) - timeToMinutes(startTime)
    totalMinutes = accumulatedMinutes + serviceDuration

    if remainingAutonomy < 15:
        return "charges"
    elif 300 - totalMinutes < 30:
        return "terminates"
    else:
        return "continues"

def updateServices(vehicles, reservations, waiting4Serv, waiting4Vehic):

    """
    Assigns drivers with their vehicles to services that were reserved.

    Requires:
    vehicles is dict with a structure as in the output of 
    getInfo.readVehiclesFile;
    reservations is list with a structure as in the output of 
    getInfo.readReservationsFile;
    waiting4Serv is list with the structure as in the output of
    getInfo.waiting4ServicesList; 
    waiting4Vehic is list with the structure as in the output of
    getInfo.waiting4VehiclesList;
    objects in reservations, waiting4Serv and waiting4Vehic
    concern the same 2 hour period p.
    Ensures:
    list of lists, where each list has the structure as in the
    output of getInfo.readServicesFile, representing the services 
    to be provided in period p upon having been reserved as they were input 
    in reservations.
    Reservations with earlier booking times are served first (lexicographic
    order of clients' names is used to resolve eventual ties).
    Drivers available earlier are assigned services first (lexicographic
    order of their names is used to resolve eventual ties) under 
    the following conditions:
    If a driver has less than 30 minutes left to reach their 5 hour 
    daily limit of accumulated activity, he is given no further service 
    in that day (with a service entry marked with "terminates") and 
    his vehicle is assigned to other driver yet with no vehicle, according 
    to the increasing hours of their arrival to the company (with another 
    service entry, marked with "standby");
    Else if a vehicle has less than 15 kms autonomy, it has to be recharged 
    (with a service entry marked with "charges") and is available 1 hour 
    later, after recharging (with another service entry, marked with 
    "standby");
    """

    reservationsOrdered = sorted(reservations, key=lambda r: (r[1], r[0]))
    
    services = []
    availableDrivers = [driver[:] for driver in waiting4Serv]
    waitingForVehicle = [driver[:] for driver in waiting4Vehic]
    
    for reservation in reservationsOrdered:
        client = reservation[0]
        startTime = reservation[1]
        endTime = reservation[2]
        circuit = reservation[3]
        kms = reservation[4]

        selectedDriver = None

        for driverInfo in availableDrivers:
            if timeToMinutes(driverInfo[4]) <= timeToMinutes(startTime):
                selectedDriver = driverInfo
                break

        if selectedDriver is None:
            standbyDrivers = [
                driverInfo for driverInfo in availableDrivers
                if driverInfo[7] == "standby"
                and timeToMinutes(driverInfo[4]) > timeToMinutes(startTime)
            ]
            if standbyDrivers:
                selectedDriver = min(
                    standbyDrivers,
                    key=lambda driverInfo: (
                        timeToMinutes(driverInfo[4]),
                        driverInfo[1]
                    )
                )
                originalDuration = timeToMinutes(endTime) - timeToMinutes(startTime)
                startTime = selectedDriver[4]
                endTime = str(
                    (timeToMinutes(startTime) + originalDuration) // 60
                ).zfill(2) + "h" + str(
                    (timeToMinutes(startTime) + originalDuration) % 60
                ).zfill(2)

        if selectedDriver != None:
            driver = selectedDriver[1]
            plate = selectedDriver[0]
            accumulatedTime = selectedDriver[8]
            autonomy = selectedDriver[9]
            kmsUsed = selectedDriver[10]
            

            status = getServiceStatus(kms, autonomy, kmsUsed, accumulatedTime, startTime, endTime)

            services.append([plate, driver, client, startTime, endTime, circuit, kms, status])
            
            if status == "continues":
                selectedDriver[3] = startTime
                selectedDriver[4] = endTime
                selectedDriver[6] = kms
                selectedDriver[7] = status
                totalMinutes = timeToMinutes(accumulatedTime)
                serviceMinutes = timeToMinutes(endTime) - timeToMinutes(startTime)
                newTotal = totalMinutes + serviceMinutes

                selectedDriver[8] = str(newTotal // 60).zfill(2) + "h" + str(newTotal % 60).zfill(2)
                selectedDriver[10] = int(kmsUsed) + int(kms)
                
                
            elif status == "charges":
                rechargeTime = timeToMinutes(endTime) + 60
                rechargeTime = min(rechargeTime, 21 * 60)
                standbyTime = str(rechargeTime // 60).zfill(2) + "h" + str(rechargeTime % 60).zfill(2)
                services.append([plate, driver, "_no_client_", standbyTime, standbyTime, "_no_circuit_", 0, "standby"])
                availableDrivers.remove(selectedDriver)
                selectedDriver[3] = standbyTime
                selectedDriver[4] = standbyTime
                selectedDriver[7] = "standby"
                selectedDriver[10] = 0
                availableDrivers.append(selectedDriver)

            elif status == "terminates":
                availableDrivers.remove(selectedDriver)
                if waitingForVehicle:
                    newDriver = waitingForVehicle.pop(0)
                    standbyTime = endTime
                    services.append([plate, newDriver[0], "_no_client_", standbyTime, standbyTime, "_no_circuit_", 0, "standby"])
        
    return services


def updateDrivers(services, drivers):
    """
    Provides an updated collection of drivers.

    Requires:
    services is list with a structure as in the output of 
    getInfo.updateServices representing the services for a 2 hour 
    period p;
    drivers is a dict with the structure as in the output of 
    getInfo.readDriversFile representing the drivers for the 2 hour 
    period immediately preceding period p.
    Ensures:
    dict of drivers updated with the information in services with 
    the structure as in the output of getInfo.readDriversFile 
    representing the drivers for the period p.
    """
    updatedDrivers = {}

    for driverName in drivers:
        originalDriverInfo = drivers[driverName]
        copiedDriverInfo = []

        for data in originalDriverInfo:
            copiedDriverInfo.append(data)

        updatedDrivers[driverName] = copiedDriverInfo

    for service in services:
        driverName = service[1]

        startTime = service[3]
        endTime = service[4]

        startTimeInMinutes = timeToMinutes(startTime)
        endTimeInMinutes = timeToMinutes(endTime)
        serviceDurationInMinutes = endTimeInMinutes - startTimeInMinutes

        previousAccumulatedTime = updatedDrivers[driverName][1]
        previousAccumulatedTimeInMinutes = timeToMinutes(previousAccumulatedTime)

        newAccumulatedTimeInMinutes = previousAccumulatedTimeInMinutes + serviceDurationInMinutes
        newAccumulatedTime = minutesToTime(newAccumulatedTimeInMinutes)

        updatedDrivers[driverName][1] = newAccumulatedTime

    return updatedDrivers



def updateVehicles(services, vehicles):
    """
    Provides an updated collection of vehicles.

    Requires:
    services is a list with a structure as in the output of
    getInfo.updateServices representing the services for a 2 hour
    period p, sorted by increasing service end time (and then by 
    plate), where each service is a list or tuple
    [plate, driver, client, startTime, endTime, circuit, kms, status],
    with kms the kilometres of the service and status one of
    "continues", "charges", "terminates" or "standby";
    vehicles is a dict with the structure as in the output of
    getInfo.readVehiclesFile representing the vehicles for the 2 hour
    period immediately preceding period p, mapping each plate to a
    list [brand, autonomy, kmsSinceLastFullCharge].
    Ensures:
    dict of vehicles updated with the information in services, with
    the structure as in the output of getInfo.readVehiclesFile
    representing the vehicles for the period p. For each service, the
    kilometres of the service are added to the kilometres driven since
    the last full charge of its vehicle; if the status of the service
    is "charges", that counter is then reset to 0, since the battery
    is fully recharged. Vehicles that do not appear in services keep
    their previous values. The input dict vehicles is not modified.
    """
    updatedVehicles = {}

    for plate in vehicles:
        originalVehicleInfo = vehicles[plate]
        copiedVehicleInfo = []

        for data in originalVehicleInfo:
            copiedVehicleInfo.append(data)

        updatedVehicles[plate] = copiedVehicleInfo

    for service in services:
        plate = service[0]
        kilometresText = service[6]
        status = service[7]

        kilometresInThisService = int(kilometresText)

        previousKilometresText = updatedVehicles[plate][2]
        previousKilometres = int(previousKilometresText)

        newKilometres = previousKilometres + kilometresInThisService
        updatedVehicles[plate][2] = newKilometres

        if status == "charges":
            updatedVehicles[plate][2] = 0

    return updatedVehicles
    


