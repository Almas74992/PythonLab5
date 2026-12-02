import re

fin = open('mailbox.txt', 'r')
fout = open('output.txt', 'w')
count = 0
unique = set()

for line in fin:
    if line.startswith('Received:'):
        ips = re.findall(r'\[(\d+\.\d+\.\d+\.\d+)\]', line)
        if ips:
            count += 1
        for ip in ips:
            print(ip)
            fout.write(ip + '\n')
            unique.add(ip)

fin.close()
fout.close()

print('Всего:', count)
print('Уникальных:', len(unique))