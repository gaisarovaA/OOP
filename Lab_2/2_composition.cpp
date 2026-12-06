#include <iostream>
#include <stdexcept>
#include <vector>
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
        if (size < 0) {
            throw invalid_argument("Size cannot be negative");
        }
        if (size > 0) {
            arr = new int[size]{};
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
    int get(int index) const;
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

int Vector::get(int index) const {
    if (index >= 0 && index < size) {
        return arr[index];
    }
    throw out_of_range("index out of range");
}

class Matrix {
private:
    int rows;
    int cols;
    Vector** data;
public:
    Matrix(int rows, int cols): rows(rows), cols(cols), data(nullptr) {
        if (rows < 0 || cols < 0) {
            throw invalid_argument("Size cannot be negative");
        }
        if (rows > 0) {
            data = new Vector*[rows]{};
            for (int i = 0; i < rows; i++) {
                    data[i] = new Vector(cols);
                }
            }
        cout << "Matrix::Matrix(), " << rows << "x" << cols << '\n';
    }
    Matrix(const Matrix& m) : rows(m.rows), cols(m.cols), data(nullptr) {
        data = new Vector*[rows]{};
        for (int i = 0; i < rows; i++) {
            data[i] = m.data[i];
        }
        cout << "Matrix::Matrix(const Matrix& m), " << rows << "x" << cols << '\n';
    }
    ~Matrix() {
        cout << "Matrix::~Matrix()\n";
        for (int i = 0; i < rows; i++) {
            delete data[i];
        }
        delete[] data;
    }
    void set(int row, int col, int value) {
        if (row < 0 || row >= rows || col < 0 || col >= cols) {
            throw out_of_range("Matrix index out of range");}
        data[row]->set(col, value);
    }
    int get(int row, int col) const {
        if (row < 0 || row >= rows || col < 0 || col >= cols) {
            throw out_of_range("Matrix index out of range");}
        return data[row]->get(col);
    }
    void print() {
        for (int i = 0; i < rows; i++) {
            data[i]->print();
        }
    }
    int getRows() const {
        return rows;
    }
    int getCols() const {
        return cols;
    }
};

class Matrix2 {
private:
    int rows;
    int cols;
    vector<Vector> data;
public:
    Matrix2(int rows, int cols): rows(rows), cols(cols), data(rows, Vector(cols)) {
        if (rows < 0 || cols < 0) {
            throw invalid_argument("Size cannot be negative");
        }
        cout << "Matrix2::Matrix2(), " << rows << "x" << cols << '\n';
    }
    Matrix2(const Matrix2& m) : rows(m.rows), cols(m.cols) {
        for (int i = 0; i < rows; i++) {
            data.push_back(m.data[i]);
        }
        cout << "Matrix2::Matrix2(const Matrix2& m), " << rows << "x" << cols << '\n';
    }
    ~Matrix2() {
        cout << "Matrix2::~Matrix2()\n";
    }
    void set(int row, int col, int value) {
        if (row < 0 || row >= rows || col < 0 || col >= cols) {
            throw out_of_range("Matrix index out of range");}
        data[row].set(col, value);
    }
    int get(int row, int col) const {
        if (row < 0 || row >= rows || col < 0 || col >= cols) {
            throw out_of_range("Matrix index out of range");}
        return data[row].get(col);
    }
    void print() {
        for (int i = 0; i < rows; i++) {
            data[i].print();
        }
    }
    int getRows() const {
        return rows;
    }
    int getCols() const {
        return cols;
    }
};

int main() {
    /*
    Matrix m(2, 3);
    m.set(0, 0, 10);
    m.set(0, 1, 20);
    m.set(0, 2, 30);
    m.set(1, 0, 40);
    m.set(1, 1, 50);
    m.set(1, 2, 60);
    m.print();
    */
    Matrix2 *m1 = new Matrix2(2, 3);
    m1->set(0, 0, 11);
    m1->set(0, 1, 22);
    m1->set(0, 2, 33);
    m1->set(1, 0, 44);
    m1->set(1, 1, 55);
    m1->set(1, 2, 66);
    Matrix2 *m2 = new Matrix2(*m1);
    m1->print();
    m2->print();
    //cout << "m[1][2] = " << m.get(1, 2) << '\n';
    //cout << "Rows: " << m.getRows() << '\n';
    //cout << "Cols: " << m.getCols() << '\n';

    delete m1;
    delete m2;
    return 0;
}
