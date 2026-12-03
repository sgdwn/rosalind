
f = open('rosalind_gc.txt')


def read_fasta(file):
  title = []
  sequence = []
  sequences = {}
  for line in f:
    line = line.strip()
    if line.startswith('>'):
      if title:
        sequences[title] = ''.join(sequence)
      title = line[1:]
      sequence = []
    else:
      sequence.append(line)
  sequences[title] = ''.join(sequence)
  return sequences

def gc_content(sequences):
  gc_dict = {}
  for title, sequence in sequences.items():
    a = 0
    t = 0
    g = 0
    c = 0
    for base in sequence:
      if base == 'A':
        a += 1
      if base == 'T':
        t += 1
      if base == 'G':
        g += 1
      if base == 'C':
        c += 1
    gc = g + c
    length = a + t + g + c
    gc_content = (gc / length) * 100
    gc_dict[title] = gc_content
  return gc_dict

def highest_gc(gc_dict):
  highest_gc = max(gc_dict, key=gc_dict.get)
  print(highest_gc)
  max_gc_pc = gc_dict.get(highest_gc)
  print(max_gc_pc)
  
sequences = read_fasta(f)
gc_dict = gc_content(sequences)
highest_gc(gc_dict)
