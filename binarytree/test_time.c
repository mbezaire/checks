#include "binarytree.c"

void updatenode(node *n, int num) {
    n->number = num;
    n->lower = NULL;
    n->higher = NULL;
}

int main(void) {
    node nodearray[7];
    int arr[] = {50, 24, 12, 302, 38, 1, 11};
    for (int i = 0; i < 7; i++) {
        updatenode(nodearray + i, arr[i]);
    }

    nodearray[0].lower = &nodearray[1];
    nodearray[1].lower = &nodearray[2];
    nodearray[0].higher = &nodearray[3];
    nodearray[1].higher = &nodearray[4];
    nodearray[2].lower = &nodearray[5];
    nodearray[5].higher = &nodearray[6];

    int searcharr[] = {0, 1, 2, 10, 11, 12, 13, 23, 24, 25, 35, 38, 40, 50, 60, 100, 302, 303};
    int results[18] = {0, 1, 0, 0,   1,  1,  0,  0,  1,  0,  0,  1,  0,  1,  0,   0,   1,   0};

    for (int i = 0; i < 18; i++) {
        int res = search(nodearray, searcharr[i]);
        printf("Searching for %i, expected %i and got %i\n", searcharr[i], results[i], res);
    }
}