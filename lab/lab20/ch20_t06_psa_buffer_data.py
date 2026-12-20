import os

file_path_name = os.path.join(os.path.dirname(
    os.path.abspath(__file__)), "outputs/ch20_t06o_output.txt")

write_file = open(file_path_name, "w")
read_file = open(file_path_name, "r")
write_file.write("Success!")
write_file.close()
print(read_file.read()
      