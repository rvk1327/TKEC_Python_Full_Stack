# input : **************welcome**********to**********java***********
# output: welcome*to*java

st = "**************welcome**********to**********java***********";
lst_words  = st.split("*");
#print(lst_words);
result = "";
for x in lst_words:
    if(x != ''):
        result = result + x +"*";

result = result[0:len(result)-1];
print(result);