class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int, int> freq;
        vector<int> ans;
        vector<vector<int>> bucket(nums.size() + 1);
        for (auto& i : nums){
            freq[i]++;
        }
        for (auto& [key,val] : freq){
            bucket[val].push_back(key);
        }
        for (int i = nums.size(); i >= 1; i--){
            for (int a : bucket[i]){
                if (ans.size() < k){
                    ans.push_back(a);
                }
                else{
                    return ans;
                }
            }
        }
        return ans;
    }
};
