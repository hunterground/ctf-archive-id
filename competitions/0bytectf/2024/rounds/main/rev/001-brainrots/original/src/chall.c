// gcc source.c -o chall

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(){
    int matrix[3][3] = {
        {367,780,426},
        {867,678,526},
        {152,213,962}};

    int secret[100] = {1840, -1006, 1525, 1684, -503, 1713, 1652, -986, 1473, 1621, -1540, 1305, 1685, -91, 1353, 1539, -1004, 1305, 1539, -1001, 1513, 1623, -1538, 1653, 1633, -65, 1541, 1840, -96, 1539, 1840, -1005, 1563, 1691, -1566, 1563, 1633, -91, 1403, 1622, -506, 1539, 1627, -96, 1351, 1621, -1001, 1485};

    char input[100];

    int i,j,k,key,tmp,salt;

    printf("[>] Flag: ");
    scanf("%100s",&input);
    for(i = 0; i < strlen(input); i++){
        tmp = (int)input[i];
        for(j = 0; j < 3 ; j++){
            for(k = 0; k < 3 ; k++){
                if((i % 3) == 0 & j == k){
                    key = matrix[j][k];
                    salt = matrix[k][j];
                    tmp = (tmp + salt) ^ key;
                } else if((i % 3) == 1 & j-k <= -1 & j!=k){
                    key = matrix[j][k];
                    salt = matrix[k][j];
                    tmp = (tmp - salt) ^ key;
                } else if((i % 3) == 2 & j-k >= 1 & j!=k){
                    key = matrix[j][k];
                    salt = matrix[k][j];
                    tmp = (tmp * (salt >> 8)) ^ key;                 
                }
            }
        }
        if(tmp != secret[i]){
            printf("[Salah!]\n");
            return 0;
        }
    }
    printf("[Benar!] Flag: %s\n", input);

    return 0;
}