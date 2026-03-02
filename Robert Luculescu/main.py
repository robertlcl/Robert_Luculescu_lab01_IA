from util.functii import manhattan_manual, manhattan_cityblock

def load_file(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()
        x = [float(i) for i in lines[0].split()]
        y = [float(i) for i in lines[1].split()]
    return x, y

if __name__ == "__main__":
    try:
        vector_x, vector_y = load_file("input.txt")
        
        rezultat_manual = manhattan_manual(vector_x, vector_y)
        rezultat_cityblock = manhattan_cityblock(vector_x, vector_y)
        
        print(f"Rezultat manual: {rezultat_manual}")
        print(f"Rezultat cityblock: {rezultat_cityblock}")
    except:
        print("Eroare")
        