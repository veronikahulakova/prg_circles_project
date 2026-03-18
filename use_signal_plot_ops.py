from signal_plot_ops import load_signal_from_txt, signal_avg, plot_signal

hodnoty = load_signal_from_txt('ekg_signal.txt')
prumer = signal_avg(hodnoty)
plot_signal(hodnoty)