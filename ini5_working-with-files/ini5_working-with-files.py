f = open('rosalind_ini5.txt', 'r')
o = open('output.txt', 'w')

line_no = 0

for line in f:
  if line_no % 2 == 1:
    o.write(line)
  line_no += 1


f.close()
o.close()
