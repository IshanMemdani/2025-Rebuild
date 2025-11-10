
def count_lines(file):
    with open(file, 'r') as f:
        l = f.readlines()
        print(f"No. of lines {file}: {len(l)}")

#In the single colon mode, provide the file name as an argument
count_lines('Refresh.py')