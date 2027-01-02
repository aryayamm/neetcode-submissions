class Solution {
public:
    bool isValidSudoku(vector<vector<char>>& board) {
        bool rows[9][9] = {};
        bool cols[9][9] = {};
        bool box[9][9] = {};
        for (int i = 0; i < 9; i++){
            for (int j = 0; j < 9; j++){
                cout << i << j << endl;
                if (board[i][j] == '.'){
                    continue;
                }
                int cur = board[i][j] - '0' - 1;

                if (rows[i][cur]){
                    return false;
                }
                else{
                    rows[i][cur] = true;
                }

                if (cols[j][cur]){
                    return false;
                }
                else{
                    cols[j][cur] = true;
                }

                int b = (i/3)*3 + (j/3);
                if (box[b][cur]){
                    return false;
                }
                else{
                    box[b][cur] = true;
                }
            }
        }
        return true;
    }
};
