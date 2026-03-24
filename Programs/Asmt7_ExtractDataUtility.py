"""
Program to extract data and send to json
"""
from gettext import find


def readFileWriteToDict(file_to_read):
    filehandler = open(file=file_to_read, mode="r+")

    filedata = filehandler.readlines()

    filehandler.close()

    print(filedata, "\n\n")

    my_dict = {}
    key=1
    for each_line in filedata:
        if each_line.startswith("123"):
            list_data_parts = each_line.split(" ")

            extract_dt = list_data_parts[3][1:]

            extract_url = list_data_parts[10][1:find('"')].replace('"',"")

            in_data_tuple = (list_data_parts[0],extract_dt, extract_url)

            my_dict[key] = in_data_tuple
            key+=1
    return my_dict

processed_data = readFileWriteToDict("sample_data.txt")

print("Returned dict is: ",processed_data)

def write_to_text_file_function(received_data, out_file):
    file_pen = open(file=out_file, mode="w+")
    for each_tuple in received_data.values():
        print(each_tuple,file=file_pen)

    file_pen.close()

write_to_text_file_function(processed_data,"sample_data_out.txt")

def write_to_json_file_function(received_data, out_json_file):
    file_pen = open(file=out_json_file, mode="w+")

    import json
    json.dump(received_data,file_pen)
    file_pen.close()

write_to_json_file_function(processed_data,"sample_data_out.json")
