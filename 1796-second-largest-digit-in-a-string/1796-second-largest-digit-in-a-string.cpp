class Solution {
public:
    int secondHighest(string s) {
        int a = -1,b = -1;
        for (char c : s){
            if(c>='0' && c<='9'){
                int n = c - '0';
                if(n>a) {b=a;a=n;}
                else if(n>b && n<a) b=n;
            }
        }
        return b;
    }
};