
from copy import deepcopy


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
    to be provided for reservations in period p. Reservations are
    processed by start time and then client name. If no eligible driver
    is available at the requested start time, the service starts when the
    earliest eligible driver becomes available.
    Drivers are prioritized by accumulated activity, availability time,
    and reverse lexicographic name order, matching the supplied examples.
    A service is assigned only if its distance and duration fit the
    vehicle autonomy and driver's daily limit.
    If less than 15 kms of autonomy remain, the service is marked "charges"
    and the driver and vehicle become available again after one hour.
    Otherwise, if less than 30 minutes remain before the daily driving limit,
    the service is marked "terminates" and the vehicle is assigned to the
    earliest eligible waiting driver.
    """

    reservationsOrdered = sorted(
        reservations,
        key=lambda reservation: (
            reservation[1],
            reservation[0]
        )
    )

    services = []

    # Waiting entries are copied so that the original waiting lists remain
    # unchanged and this function can update the copied entries.
    availableDrivers = deepcopy(waiting4Serv)
    waitingForVehicle = deepcopy(waiting4Vehic)

    def sortAvailableDrivers():
        availableDrivers.sort(key=lambda driverInfo: driverInfo[1], reverse=True)
        availableDrivers.sort(
            key=lambda driverInfo: timeToMinutes(driverInfo[4])
        )
        availableDrivers.sort(
            key=lambda driverInfo: 0
            if timeToMinutes(driverInfo[8]) == 0
            else 1
        )

    for reservation in reservationsOrdered:
        client = reservation[0]
        requestedStart = reservation[1]
        requestedEnd = reservation[2]
        circuit = reservation[3]
        kms = reservation[4]
        reservationStart = timeToMinutes(requestedStart)
        serviceDuration = (
            timeToMinutes(requestedEnd) - reservationStart
        )
        kilometres = int(kms)

        sortAvailableDrivers()
        selectedDriver = None
        serviceStart = None

        for driverInfo in availableDrivers:
            availableTime = timeToMinutes(driverInfo[4])
            candidateStart = max(reservationStart, availableTime)
            accumulatedMinutes = timeToMinutes(driverInfo[8])
            remainingAutonomy = (
                int(driverInfo[9]) - int(driverInfo[10])
            )

            if (
                accumulatedMinutes + serviceDuration <= 300
                and remainingAutonomy >= kilometres
            ):
                selectedDriver = driverInfo
                serviceStart = candidateStart
                break

        if selectedDriver is None:
            continue

        serviceEnd = serviceStart + serviceDuration
        startTime = minutesToTime(serviceStart)
        endTime = minutesToTime(serviceEnd)
        driver = selectedDriver[1]
        plate = selectedDriver[0]
        accumulatedTime = selectedDriver[8]
        autonomy = selectedDriver[9]
        kmsUsed = selectedDriver[10]

        status = getServiceStatus(
            kms,
            autonomy,
            kmsUsed,
            accumulatedTime,
            startTime,
            endTime
        )

        services.append([
            plate,
            driver,
            client,
            startTime,
            endTime,
            circuit,
            kms,
            status
        ])

        if status == "continues":
            selectedDriver[3] = startTime
            selectedDriver[4] = endTime
            selectedDriver[6] = kms
            selectedDriver[7] = status

            accumulatedMinutes = timeToMinutes(accumulatedTime)
            serviceMinutes = timeToMinutes(endTime) - timeToMinutes(startTime)
            newAccumulatedMinutes = accumulatedMinutes + serviceMinutes

            selectedDriver[8] = minutesToTime(newAccumulatedMinutes)
            selectedDriver[10] = int(kmsUsed) + int(kms)

        elif status == "charges":
            rechargeMinutes = serviceEnd + 60
            standbyTime = minutesToTime(rechargeMinutes)

            accumulatedMinutes = timeToMinutes(accumulatedTime)
            selectedDriver[8] = minutesToTime(
                accumulatedMinutes + serviceDuration
            )

            services.append([
                plate,
                driver,
                "_no_client_",
                standbyTime,
                standbyTime,
                "_no_circuit_",
                0,
                "standby"
            ])

            # The same driver and vehicle become available again after the
            # one-hour recharge. Update their availability in the copied list.
            selectedDriver[3] = standbyTime
            selectedDriver[4] = standbyTime
            selectedDriver[6] = 0
            selectedDriver[7] = "standby"
            selectedDriver[10] = 0

        elif status == "terminates":
            availableDrivers.remove(selectedDriver)

            if waitingForVehicle:
                newDriverName = waitingForVehicle.pop(0)[0]

                services.append([
                    plate,
                    newDriverName,
                    "_no_client_",
                    endTime,
                    endTime,
                    "_no_circuit_",
                    0,
                    "standby"
                ])

                availableDrivers.append([
                    plate,
                    newDriverName,
                    "_no_client_",
                    endTime,
                    endTime,
                    "_no_circuit_",
                    0,
                    "standby",
                    "00h00",
                    autonomy,
                    int(kmsUsed) + kilometres
                ])

    if reservationsOrdered:
        earliestReservationStart = min(
            timeToMinutes(reservation[1])
            for reservation in reservationsOrdered
        )
        periodStart = (
            9 * 60
            + ((earliestReservationStart - 9 * 60) // 120) * 120
        )
        periodEnd = periodStart + 120

        for driverInfo in waiting4Serv:
            if (
                driverInfo[7] == "continues"
                and timeToMinutes(driverInfo[4]) > periodEnd
            ):
                services.append([
                    driverInfo[0],
                    driverInfo[1],
                    "_no_client_",
                    driverInfo[3],
                    driverInfo[4],
                    "_no_circuit_",
                    0,
                    "standby"
                ])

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
    representing the drivers for the period p. Entries marked "standby"
    do not add driving time.
    """
    # Create an independent copy because the original collection belongs
    # to the previous period and must not be modified directly.
    # deepcopy creates independent copies of the dictionary and every list
    # stored inside it. This prevents changes to updatedDrivers from changing
    # the drivers dictionary from the previous period.
    updatedDrivers = deepcopy(drivers)

    # Visit every service assigned to the current period.
    for service in services:
        if service[7] == "standby":
            continue

        # In a service, index 1 contains the driver's name.
        driverName = service[1]

        # Index 3 contains the start time and index 4 the end time.
        startTime = service[3]
        endTime = service[4]

        # Convert the text times into minutes before subtracting them.
        startTimeInMinutes = timeToMinutes(startTime)
        endTimeInMinutes = timeToMinutes(endTime)

        # The difference is the duration of this particular service.
        serviceDurationInMinutes = endTimeInMinutes - startTimeInMinutes

        # Index 1 of the driver's copy contains the accumulated time.
        previousAccumulatedTime = updatedDrivers[driverName][1]

        # Convert the previous accumulated time so it can be added.
        previousAccumulatedTimeInMinutes = timeToMinutes(previousAccumulatedTime)

        # Add this service's duration to the accumulated driving time.
        newAccumulatedTimeInMinutes = previousAccumulatedTimeInMinutes + serviceDurationInMinutes

        # Convert the total back to the project's "HHhMM" format.
        newAccumulatedTime = minutesToTime(newAccumulatedTimeInMinutes)

        # Replace the old accumulated time in the copied driver data.
        updatedDrivers[driverName][1] = newAccumulatedTime

    # Return the complete updated collection of drivers.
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
    # Create an independent copy because the original vehicle collection
    # belongs to the period immediately before the current period.
    # Create a deep copy of the vehicles and process independent copies of
    # the services. This ensures neither input collection is modified.
    updatedVehicles = deepcopy(vehicles)
    servicesOrdered = sorted(
        deepcopy(services),
        key=lambda service: (service[4], service[0])
    )

    # Visit every service in output order: end time, then plate.
    for service in servicesOrdered:
        # In a service, index 0 contains the vehicle plate.
        plate = service[0]

        # Index 6 contains the kilometres travelled by this service.
        kilometresText = service[6]

        # Index 7 contains the service status.
        status = service[7]

        # Kilometres arrive as text, so convert them to an integer.
        kilometresInThisService = int(kilometresText)

        # A standby entry has no travelled kilometres. It must not reset
        # the vehicle's counter in updateVehicles.
        if status == "standby":
            continue

        # Index 2 contains kilometres travelled since the last full charge.
        previousKilometresText = updatedVehicles[plate][2]
        previousKilometres = int(previousKilometresText)

        # Add the kilometres travelled in this service.
        newKilometres = previousKilometres + kilometresInThisService
        updatedVehicles[plate][2] = newKilometres

        # "charges" is the last service before the vehicle enters recharge.
        # Counting the travelled kilometres first is important, and then the
        # full recharge resets the kilometre counter to zero.
        if status == "charges":
            updatedVehicles[plate][2] = 0

    # Return the complete updated collection of vehicles.
    return updatedVehicles
    


