"""
Problem: Lists
Difficulty: Easy
Category: Basic Data Types

Description:
Consider a list (list = []). You can perform the following commands:

insert i e: Insert integer e at position i.
print: Print the list.
remove e: Delete the first occurrence of integer e.
append e: Insert integer e at the end of the list.
sort: Sort the list.
pop: Pop the last element from the list.
reverse: Reverse the list.

Initialize your list and read in the value of n followed by n lines of commands 
where each command will be of the 7 types listed above. 
Iterate through each command in order and perform the corresponding operation on your list.

Example:
N = 4
append 1
append 2
insert 3 1
print

append 1: Append 1 to the list, arr = [1].
append 2: Append 2 to the list, arr = [1, 2].
insert 3 1: Insert 3 at index 1, arr = [1, 3, 2].
print: Print the array.

Output:
[1, 3, 2]

Input Format:
The first line contains an integer, N, denoting the number of commands.
Each line i of the N subsequent lines contains one of the commands described above.

Constraints:
The elements added to the list must be integers.

Output Format:
For each command of type print, print the list on a new line.

Sample Input 0:
12
insert 0 5
insert 1 10
insert 0 6
print
remove 6
append 9
append 1
sort
print
pop
reverse
print

Sample Output 0:
[6, 5, 10]
[1, 5, 9, 10]
[9, 5, 1]
"""

if __name__ == '__main__':
    N = int(input())
    l = []
    out = []
    for i in range(N):
        s = input()
        q = s.split()
        if q[0] == 'insert':
            l.insert(int(q[1]), int(q[2]))
        if q[0] == 'print':
            out.append(l[:])
        if q[0] == 'remove':
            l.remove(int(q[1]))
        if q[0] == 'append':
            l.append(int(q[1]))
        if q[0] == 'sort':
            l.sort()
        if q[0] == 'pop':
            l.pop()
        if q[0] == 'reverse':
            l.reverse()
    for r in out:
        print(r)
