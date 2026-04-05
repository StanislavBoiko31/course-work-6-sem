import matplotlib.pyplot as plt

sizes = [100, 200, 300, 400, 500]

times = {
    'p=2':  [0.3223, 1.4525, 4.4205, 10.5457, 19.8147],
    'p=4':  [0.3028, 1.1311, 3.3915,  7.4147, 13.9065],
    'p=8':  [0.3182, 0.8690, 2.1200,  4.6083,  8.5235],
    'p=12': [0.3321, 0.7309, 1.7629,  3.3874,  6.2556],
    'p=16': [0.3772, 0.7286, 1.6357,  2.9657,  5.2525],
    'p=20': [0.4468, 0.8413, 1.8774,  3.7796,  6.6591],
    'p=25': [0.5331, 0.9039, 1.8080,  3.4408,  6.0454],
    'Sequential': [0.3004, 2.3036, 7.6034, 18.3889, 34.5754],
}

plt.figure(figsize=(10, 6))

styles = {
    'p=2':  ('o', '-'),
    'p=4':  ('s', '-'),
    'p=8':  ('^', '-'),
    'p=12': ('D', '-'),
    'p=16': ('v', '-'),
    'p=20': ('x', '-'),
    'p=25': ('+', '-'),
    'Sequential': ('o', '--'),
}

for label, vals in times.items():
    marker, linestyle = styles[label]
    linewidth = 2.5 if label == 'Sequential' else 1.5
    plt.plot(sizes, vals, marker=marker, linestyle=linestyle,
             linewidth=linewidth, label=label)

plt.xlabel('Кількість вершин (n)', fontsize=13)
plt.ylabel('Час виконання, секунди', fontsize=13)
plt.title('Час виконання послідовного та паралельного алгоритму', fontsize=14)
plt.legend(fontsize=11)
plt.grid(True, linestyle='--', alpha=0.6)
plt.xticks(sizes)
plt.tight_layout()
plt.savefig('plot_time.png', dpi=150)
plt.show()


sizes = [100, 200, 300, 400, 500]

speedups = {
    'p=2':  [0.93, 1.59, 1.72, 1.74, 1.74],
    'p=4':  [0.99, 2.04, 2.24, 2.48, 2.49],
    'p=8':  [0.94, 2.65, 3.59, 3.99, 4.06],
    'p=12': [0.90, 3.15, 4.31, 5.43, 5.53],
    'p=16': [0.80, 3.16, 4.65, 6.20, 6.58],
    'p=20': [0.67, 2.74, 4.05, 4.87, 5.19],
    'p=25': [0.56, 2.55, 4.21, 5.34, 5.72],
}

plt.figure(figsize=(10, 6))

markers = ['o', 's', '^', 'D', 'v', 'x', '+']

for (label, vals), marker in zip(speedups.items(), markers):
    plt.plot(sizes, vals, marker=marker, linestyle='-',
             linewidth=1.5, label=label)

plt.axhline(y=1.0, color='black', linestyle='--', linewidth=1.2, label='S=1 (без прискорення)')

plt.xlabel('Кількість вершин (n)', fontsize=13)
plt.ylabel('Прискорення S', fontsize=13)
plt.title('Прискорення паралельного алгоритму відносно послідовного', fontsize=14)
plt.legend(fontsize=11)
plt.grid(True, linestyle='--', alpha=0.6)
plt.xticks(sizes)
plt.tight_layout()
plt.savefig('plot_speedup.png', dpi=150)
plt.show()



