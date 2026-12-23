#sets
#Unordered, Unindexed, Mutable, {} , does not allow duplicate members

st = {"python",12.34,100,True,"python"};
print(type(st));
print(st);
st.add("Django");
print(st);
st.remove("python");
print(st);
#print(st[2]);
#print(st[1:3]); # error

st = {10,20,30};
st1 = {30,40,50};

st2 = st.union(st1);
print(st2);
st3 = st1.difference(st);
print(st3);
st4 = st1.intersection(st);
print(st4);
st5 = st.symmetric_difference(st1);
print(st5);

st = {"python",12.34,100,True,"python"};
#st.remove(85.74);
st.discard(85.74);
print(st);

st = {10,20,30};
st1 = st.copy();
print(st1);

st.clear();
len(st);

lst = [45,12,35,74,16,78];
lst1 = sorted(lst);
print(lst1);
