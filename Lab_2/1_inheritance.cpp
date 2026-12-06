#include <iostream>
#include <stdexcept>
using namespace std;

class Vector {
private:
    int size;
    int *arr;
public:
    Vector() : size(0), arr(nullptr) {
        cout << "Vector::Vector()\n";
    }
    Vector(int size) : size(size), arr(nullptr) {
        if (size > 0) {
            arr = new int[size]{};
        }
        else {
            if (size < 0) {
                throw invalid_argument("Size cannot be negative");
            }
        }
        cout << "Vector::Vector(int size), size = " << size << '\n';
    }
    Vector(const Vector& v) : size(v.size), arr(nullptr) {
        if (size > 0) {
            arr = new int[size];
            for (int i = 0; i < size; i++) {
                arr[i] = v.arr[i];
            }
        }
        cout << "Vector::Vector(const Vector& v), size = " << size << '\n';
    }
    virtual ~Vector() {
        cout << "Vector::~Vector(), size = " << size << '\n';
        this->print();
        delete[] arr;
    }
    void set(int index, int value) {
        if (index >= 0 && index < size) {
            arr[index] = value;
        }
        else {
            throw out_of_range("index out of range");
        }
    }
    int get(int index);
    int getSize() {
        return size;
    }
    virtual void print() {
        cout << "Vector: (";
        for (int i = 0; i < size - 1; i++) {
            cout << arr[i] << ", ";
        }
        if (size > 0) {
            cout << arr[size - 1];
        }
        cout << ")\n";
    }
};

int Vector::get(int index) {
    if (index >= 0 && index < size) {
        return arr[index];
    }
    throw out_of_range("index out of range");
}

class Vector2D : public Vector {
public:
    Vector2D() : Vector(2) {
        cout << "Vector2D::Vector2D()\n";
    }
    Vector2D(int x, int y) : Vector(2) {
        set(0, x);
        set(1, y);
        cout << "Vector2D::Vector2D(int x, int y)\n";
    }
    Vector2D(const Vector2D& v) : Vector(v) {
        cout << "Vector2D::Vector2D(const Vector2D &v)\n";
    }
    void set(int index, int value) {
        Vector::set(index, value);
    }
    void print() override {
        cout << "Vector2D: (" << get(0) << ", " << get(1) << ")\n";
    }
    int lengthSquared() {
        return get(0) * get(0) + get(1) * get(1);
    }
    ~Vector2D() {
        cout << "Vector2D::~Vector2D()\n";
    }
};

int main() {
    Vector a;
    printf("a.size = %d\n", a.getSize());

    Vector b(4);
    for (int i = 0; i < b.getSize(); i++) {
        int x;
        cin >> x;
        b.set(i, x);
    }
    b.print();
    cout << "b[3] = " << b.get(3) << '\n';

    Vector c(b);
    c.print();

    Vector *pa = new Vector(5);
    Vector *pb = new Vector(*pa);
    pb->print();
    //Vector *pc = pb;
    //delete pc;
    //pb->print();
    Vector2D *a2 = new Vector2D;
    Vector2D *b2 = a2;
    Vector2D c2(0,1);

    Vector *d2 = new Vector2D(1,2);
    d2->print();

    a2->lengthSquared();
    //d2->lengthSquared();
    delete d2;

    delete pa;
    delete pb;
    delete a2;
    delete b2;
    return 0;
}
