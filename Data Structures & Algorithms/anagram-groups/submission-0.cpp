class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        std::vector<std::vector<string>> result= {};
        vector<int> addCounter(strs.size());
        for(int i = 0; i < strs.size(); i++) {
            vector<string> temp = {};
            vector<string> temp2 = {};
            for(int j = i + 1; j < strs.size(); j++) {
                std::string string1 = strs[i];
                std::string string2 = strs[j];
                sort(string1.begin(), string1.end());
                sort(string2.begin(), string2.end());
                if(string1 == string2) {
                    if(addCounter[i] != 1) {
                        temp.push_back(strs[i]);
                        addCounter[i] = 1;
                    }
                    if(addCounter[j] != 1) {
                        temp.push_back(strs[j]);
                        addCounter[j] = 1;
                    }
                }
            }
            if(temp.size() > 0) {
                result.push_back(temp);
            } 
            else {
                if(addCounter[i] != 1) {
                    temp2.push_back(strs[i]);
                    result.push_back(temp2);
                }
            }
        }
        return result;
    }
};
