import glob
file, = glob.glob('/input/*')
for a in open(file).read().split(' ')[1:]:
  b=int(a.split()[0]);j, n=map(a.index, 'ES');a=[*a+' '*b];r=[n];s={j: -1, n: 0}
  for i in r:
   for n in i+~b, i-~b, i-1, i+1:
    if a[n] in'.ES': a[n]=' ';r+=[n];s[n]=s[i]+1
  print(s[j], file=open(file.replace('in','out'),'a'))