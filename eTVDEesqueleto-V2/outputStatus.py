
from copy import deepcopy
from pathlib import Path


def writeDriversFile(drivers, fileName, header):
    """
    Writes a collection of drivers into a file.

    Requires:
    drivers a dict with the structure as in the output of 
    getInfo.readDriversFile representing the drivers;
    fileName is str with the name of a .txt file;
    header is a string with a header as in the examples provided;
    drivers, fileName and header concern the same 2 hour period p;
    Ensures:
    writing of file named fileName containing the collection of 
    drivers in drivers, organized as in the examples in "enunciado",
    concerning period p.
    """



def writeVehiclesFile(vehicles, fileName, header):
    """
    <to be completed by students>
    """



def writeServicesFile(services, fileName, header):
	"""
	Writes a collection of services into a file.

	Requires:
	services is list with a structure as in the output of 
	planning.updateServices representing the services for a 2 hour 
	period p;
	fileName is str with the name of a .txt file;
	header is a string with a header as in the examples provided;
	services, fileName and header concern the same 2 hour period p;
	Ensures:
	writing of file named fileName containing the collection of services in
	services, organized as in the examples in "enunciado", concerning period p.
	"""
    
	#Get a deepcopy to ensure the forthcoming sort affects the copy only
	services = deepcopy(services)
	
	#Sorting
	services.sort(key=lambda x: (x[4], x[0]))
    
	#From list to string
	servicesContent = "\n".join(
		[
			header+"Services:", 
			*[", ".join(map(str, service)) for service in services]
		]
	)
	
	#Prepare the name of the sub-folder
	per = fileName[7:12]
	outputName = "output"+per
	
	# Get the directory where the present module is located
	moduleDir = Path(__file__).resolve().parent
	
	# Create the subdirectory next to the present module if it does not already exist
	outFolder = moduleDir / outputName
	outFolder.mkdir(exist_ok=True)
	
	#Writing in the file
	outFilePath = outFolder / fileName
	outFile = open(outFilePath, "w")
	outFile.write(servicesContent)
	outFile.close()


