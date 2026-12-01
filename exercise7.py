#1
void printList() {
    Node* current = head;

    while (current != nullptr) {
        cout << current->data << " ";
        current = current->next;
    }

    cout << endl;
}



#2
int get_last_element() {
    if (head == nullptr) {
        cout << "List is empty" << endl;
        return -1;
    }

    Node* current = head;

    while (current->next != nullptr) {
        current = current->next;
    }

    return current->data;
}



#3
void reverse() {
    Node* previous = nullptr;
    Node* current = head;
    Node* next = nullptr;

    while (current != nullptr) {
        next = current->next;
        current->next = previous;

        previous = current;
        current = next;
    }

    head = previous;
}



#4
#include <iostream>
#define SIZE 100
using namespace std;

class Stack {
    int arr[SIZE];
    int top;

public:
    Stack() {
        top = -1;
    }

    void push(int value) {
        if (isFull()) {
            cout << "Stack overflow" << endl;
            return;
        }

        arr[++top] = value;
    }

    int pop() {
        if (isEmpty()) {
            cout << "Stack underflow" << endl;
            return -1;
        }

        return arr[top--];
    }

    bool isEmpty() {
        return top == -1;
    }

    bool isFull() {
        return top == SIZE - 1;
    }
};

void reverse_array(int arr[], int n) {
    Stack s;

    // Push all elements onto the stack
    for (int i = 0; i < n; i++) {
        s.push(arr[i]);
    }

    // Pop elements back into the array
    for (int i = 0; i < n; i++) {
        arr[i] = s.pop();
    }
}

int main() {
    int arr[] = {1, 2, 3, 4, 5};
    int n = 5;

    reverse_array(arr, n);

    for (int i = 0; i < n; i++) {
        cout << arr[i] << " ";
    }

    cout << endl;

    return 0;
}
