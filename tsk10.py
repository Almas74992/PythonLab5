import re

fin = open('mailbox.txt', 'r')
fout = open('output.txt', 'w')
count = 0

for line in fin:
    m = re.search(r'^Subject: (.*gradebook.*)', line)
    if m:
        value = m.group(1)
        print(value)
        fout.write(value + '\n')
        count += 1

fin.close()
fout.close()

print('Затронуто строк:', count)