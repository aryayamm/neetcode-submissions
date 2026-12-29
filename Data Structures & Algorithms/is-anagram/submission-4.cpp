class Solution {
public:
    bool isAnagram(string s, string t) {
        unordered_map<char, int> ss;
        unordered_map<char, int> tt;
        for (char c : s){
            ss[c] += 1; 
        }
        for (char c : t){
            tt[c] += 1;
        }
        for (auto& [key, val] : ss){
            if (ss[key] != tt[key]){
                return false;
            }
        }
        for (auto& [key, val] : tt){
            if (ss[key] != tt[key]){
                return false;
            }
        }
        return true;
    }
};
