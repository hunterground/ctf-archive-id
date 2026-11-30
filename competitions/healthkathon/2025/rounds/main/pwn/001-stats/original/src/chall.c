// gcc -o chall chall.c -fstack-protector-strong -D_FORTIFY_SOURCE=2 -Wformat -Wformat-security -pie -fPIE -Wl,-z,relro,-z,now
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct stats {
  double mean;
  double median;
  double mode;
  double *data_points;
} stats;

stats *savedResult;

void setup() {
	setvbuf(stdout, NULL, _IONBF, 0);
	setvbuf(stdin, NULL, _IONBF, 0);
	setvbuf(stderr, NULL, _IONBF, 0);
}

long mean(long a[], int b){
    long res = 0;
    for (int i = 0; i < b; i++) {
        res += a[i];
    }
    res = res / b;
    return res;
}

long median(long a[], int n){
    long res;
    if ( n % 2 == 0){
    res = (a[n/2] + a[n/2+1])/2.0 ;
    } else {
    res = a[n/2 + 1];
    }
    return res;
}

long mode(long a[],int n){
   long res = 0;
   int maxCount = 0, i, j;

   for (i = 0; i < n; ++i) {
      int count = 0;
      
      for (j = 0; j < n; ++j) {
         if (a[j] == a[i])
         ++count;
      }
      
      if (count > maxCount) {
         maxCount = count;
         res = a[i];
      }
   }

   return res;
}

void statsBanner() {
    printf("==============================================\n");
    printf("||      📝 Welcome to Stats Calculator 📝      ||\n");
    printf("||    Calculate statistics from your data!    ||\n");
    printf("==============================================\n\n");
}

void calculateStats() {
    int total_data;
    double *data_points;

    stats *stats_result = calloc(1, sizeof(stats));
    if (!stats_result) {
        printf("Failed to allocate memory\n");
        return;
    }

    printf("How many data points will you enter? ");
    scanf("%d",&total_data);
    
    if(total_data > 256){
        printf("Too many data point!\n");
        return;
    }

    data_points = calloc(total_data, sizeof(double));
    if (!data_points) {
        printf("Failed to allocate memory\n");
        return;
    }
    
    stats_result->data_points = data_points;

    for (int i = 0; i <= total_data; i++) {
        printf("Enter data %d: ", i);
        scanf("%lf", &stats_result->data_points[i]);
    }

    stats_result->mean = mean(stats_result->data_points, total_data);
    stats_result->median = median(stats_result->data_points, total_data);
    stats_result->mode = mode(stats_result->data_points, total_data);
    
    savedResult = stats_result;

    printf("✅ Stats calculated successfully!\n");
}

void showResult() {
    if (!savedResult) {
        printf("❌ No result found! Please calculate stats first.\n");
        return;
    }

    printf("📊 Calculated Statistics:\n");
    printf("Mean: %ld\n", (long)savedResult->mean);
    printf("Median: %ld\n", (long)savedResult->median);
    printf("Mode: %ld\n", (long)savedResult->mode);
}

void saveResult() {
    if (!savedResult) {
        printf("❌ No result to save!\n");
        return;
    }

    free(savedResult->data_points);
    free(savedResult);
    savedResult->data_points = NULL;
    savedResult = NULL;
    printf("✅ Saved result successfully!\n");
}

void menu() {
    int choice;

    do {
        printf("\n==== 📝 Main Menu 📝 ====\n");
        printf("1. Calculation\n");
        printf("2. Save Result\n");
        printf("3. Show Result\n");
        printf("4. Exit\n");
        printf("=========================\n");
        printf("Choose your option: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1:
                calculateStats();
                break;
            case 2:
                saveResult();
                break;
            case 3:
                showResult();
                break;
            case 4:
                printf("👋 Thank you for using Stats Calculator!\n");
                break;
            default:
                printf("❌ Invalid choice, try again!\n");
        }
    } while (choice != 4);
}

int main() {
    setup();
    statsBanner();
    menu();
    return 0;
}