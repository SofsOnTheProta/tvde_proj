

def readDriversFile(fileName):
	"""
	Reads a given file with a list of drivers into a data collection.
	
	Requires:
	fileName is str with the name of a .txt file containing
	a list of drivers organized as indicated in "enunciado do projeto".
	Ensures:
	dict where each item corresponds to a driver listed in 
	file with fileName, a key is the string with the name of a driver, 
	and a value is the list with the other elements belonging to that 
	driver, in the order provided in the respective line in the file.
	"""
    
	# Read file into a list of its lines
	inFile = open(fileName, "r")
	allContent = inFile.readlines()
	inFile.close()
	
	# Ignoring header, turn each line into a list of elements, putting all lists in a list
	contentDrivers = [[l.strip() for l in line.split(",")] for line in allContent[7:]]
        
	# Create output dictionary
	driversDict = {driver[0]: driver[1:] for driver in contentDrivers}
    
	return driversDict



def readVehiclesFile(fileName):
    """
    <to be completed by students>
    
    Ensures:
    dict where each item corresponds to a vehicle listed in 
    file with fileName, a key is the string with the plate of a vehicle, 
    ...
    <to be completed by students>
    """


def readServicesFile(fileName):
    """
    <to be completed by students>

    Ensures:
    list of lists, where each list corresponds to a service listed 
    in file with fileName and its elements are the elements 
    belonging to that service in the order provided in the lines of 
    the file.
    """


def readReservationsFile(fileName):
    """
    <to be completed by students>

    Ensures:
    list of lists, where each list corresponds to a reservation
    listed in file with fileName and ...
    
    <to be completed by students>
    """


def waiting4ServicesList(drivers, vehicles, serv):
    """
    Organizes a waiting list of active drivers with their assigned 
    vehicles.

    Requires:
    drivers is a dict with a structure as in the output 
    of readDriversFile;
    vehicles is a dict with the structure as in the output
    of readVehiclesFile;
    serv is a list with the structure as in the output
    of readServicesFile;
    the objects in drivers, vehicles and serv concern the same period.
    Ensures:
    a list L of lists with a structure similar to the output of 
    readServicesFile obtained by:
    extracting the subset of serv list where each list in that subset
    corresponds to the last representation of an active driver
    (older representations and terminated drivers are excluded); 
    and appending to each list of that subset 3 further elements, 
    one with the accumulated time of the driver, other with autonomy of 
    his vehicle in kilometers for a fully charged batery and another with 
    the accumulated kilometers of that vehicle;
    in this list L:
    drivers with vehicles assigned and with no activity yet in the day have 
    priority over all others;
    for other drivers, those terminating their services earlier have 
    priority over the ones terminating later;
    Lexicographic order of drivers's names decides eventual ties in each 
    case above.
    """


def waiting4VehiclesList(waiting4Serv, drivers):
    """
    Organizes a waiting list of drivers waiting for vehicles to 
    become available.

    Requires:
    waiting4Serv is list with the structure as in the 
    output of waiting4ServicesList, concerning a 2 hour period p;
    drivers is a dict with a structure as in the output of readDriversFile 
    concerning a 2 hour period immediately preceding that period p; 
    Ensures:
    a list of tuples, where each tuple represents a driver waiting 
    for a vehicle to become available so that he can start taking services;
    in each tuple, the first element is the name of the driver and 
    the second element is the hour he arrived at the company; this list
    of tuples is ordered according to the increasing order of the second 
    element of the tuples, and concerns period p.
    """




