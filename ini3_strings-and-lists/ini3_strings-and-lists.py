string = "f4Frw8JyhP0TeratoscincusE5pu5skJqhGTt9MjbKJHIOCtCh5DVB5QDpSjXf8oFduCo1agGnWb6nhXZS1vPKtfTKMhBPeqS5cHBtU75hqPgseiaf3LDtEe26dEt8yy1V2aiT6QfILIhNSSMuAVNnC3fevJwz0hquadriocellataJSZtCAby2jLxp3mIdp5."

slicing = 11, 23, 160, 173


a = slicing[0]
b = slicing[1]+1
c = slicing[2]
d = slicing[3]+1

ab = string[a:b]

cd = string[c:d]

print(ab + " " + cd)

