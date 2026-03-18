import matplotlib.pyplot as plt
def load_signal_from_txt(path):
    with open(path, 'r') as file:
        values = []
        lines = file.readlines()
        for line in lines:
            value = float(line)
            values.append(value)
    return values

def signal_min(values):
    return min(values)

def signal_max(values):
    return max(values)

def signal_avg(values):
    return sum(values)/len(values)

def plot_signal(values):
    plt.plot(values)
    plt.show()

if __name__ == "__main__":
    hodnoty = load_signal_from_txt('ekg_signal.txt')
    print(load_signal_from_txt('ekg_signal.txt'))
    print(signal_min(hodnoty))
    print(signal_max(hodnoty))
    print(signal_avg(hodnoty))
    plot_signal(hodnoty)