# String: Collection of characters enclosed with single/double/triple quotes

# w e   l   c   o      m    e
# 0 1   2   3   4      5   6  
# immutable

st = "welcome";
st.upper();
print(st);

# const st = "welcome";
# st = "hello"; error

st = 'welcome';
st1 = "hello world";
st2 = """ welcome to python 
            hello python
        """;

print(st[3]);
print(st[1:5]);

res1 = st.upper();
print(res1);
res2 = st1.capitalize();
print(res2);
res3 = st1.title();
print(res3);
res4 = st1.casefold();
print(res4);
res5 = st1.center(5);
print(res5);
res6 = st1.encode("utf16");
print(res6);
res7 = st1.expandtabs(5);
print(res7);
res8 = st.endswith('ome');
print(res8);
res9 = st.startswith('wel');
print(res9);
res10 = st.index('e'); # welcome
print(res10);
print(st.isalnum());
print(st.isalpha());
print(st.isascii());
print(st.isdecimal());
print(st.isdigit());
print(st.isidentifier()); #check
st4 = "python is a python programming";
print(st4.count("p"));
st5 = "     welcome      ";
print(st5.rstrip());
print(st5.lstrip());
print(st5.strip());
print(st5.replace("elc","ABC"));
res11 = st4.split(" ");
print(res11);

# input : **************welcome**********to**********java***********
# output: welcome*to*java









