# import the necessary modules and libraries
import json, unittest, datetime

# use the open function to read the three json files
with open("./data-1.json","r") as f:
    jsonData1 = json.load(f)
with open("./data-2.json","r") as f:
    jsonData2 = json.load(f)
with open("./data-result.json","r") as f:
    jsonExpectedResult = json.load(f)

# convert json data from format 1 to the expected unified format
def convertFromFormat1(jsonObject):
    # Split the slash-separated location string into parts
    locationParts = jsonObject["location"].split("/")

    result = {
        "deviceID": jsonObject["deviceID"],
        "deviceType": jsonObject["deviceType"],
        "timestamp": jsonObject["timestamp"],  # already in ms since epoch
        "location": {
            "country": locationParts[0],
            "city": locationParts[1],
            "area": locationParts[2],
            "factory": locationParts[3],
            "section": locationParts[4]
        },
        "data": {
            "status": jsonObject["operationStatus"],  # rename field
            "temperature": jsonObject["temp"]          # rename field
        }
    }
    return result


# convert json data from format 2 to the expected unified format
def convertFromFormat2(jsonObject):
    # Convert ISO 8601 timestamp string to milliseconds since epoch
    dt = datetime.datetime.strptime(jsonObject["timestamp"], "%Y-%m-%dT%H:%M:%S.%fZ")
    timestamp = round((dt - datetime.datetime(1970, 1, 1)).total_seconds() * 1000)

    result = {
        "deviceID": jsonObject["device"]["id"],    # extract from nested device object
        "deviceType": jsonObject["device"]["type"], # extract from nested device object
        "timestamp": timestamp,                     # use converted timestamp
        "location": {
            "country": jsonObject["country"],
            "city": jsonObject["city"],
            "area": jsonObject["area"],
            "factory": jsonObject["factory"],
            "section": jsonObject["section"]
        },
        "data": jsonObject["data"]  # already in correct format
    }
    return result


def main(jsonObject):
    result = {}

    # Detect format: Format 2 has a nested "device" key, Format 1 does not
    if jsonObject.get("device") == None:
        result = convertFromFormat1(jsonObject)
    else:
        result = convertFromFormat2(jsonObject)

    return result


# Test cases using unittest module
class TestSolution(unittest.TestCase):

    # Sanity test to ensure the expected result loads correctly
    def test_sanity(self):
        result = json.loads(json.dumps(jsonExpectedResult))
        self.assertEqual(result, jsonExpectedResult)

    def test_dataType1(self):
        result = main(jsonData1)
        self.assertEqual(result, jsonExpectedResult, "Converting from Type 1 failed")

    def test_dataType2(self):
        result = main(jsonData2)
        self.assertEqual(result, jsonExpectedResult, "Converting from Type 2 failed")

if __name__ == "__main__":
    unittest.main()
