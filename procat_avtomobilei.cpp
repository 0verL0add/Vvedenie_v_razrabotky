#include <iostream>
#include <string>
#include <locale.h>
#include <windows.h>
using namespace std;

// 1. Базовый класс Персона

class Persona {
protected:
    string name;
    string surname;

public:
    Persona(string n, string s) : name(n), surname(s) {}
    virtual ~Persona() = default;

    string getFullName() const {
        return surname + " " + name;
    }
};

// 2. Класс Машина
class Car {
public:
    string manufacturer;
    string model;
    double pricePerHour;

    Car(string man, string mod, double price) 
        : manufacturer(man), model(mod), pricePerHour(price) {}

    string getCarInfo() const {
        return manufacturer + " " + model;
    }
};

// 3. Класс Клиент (наследник Персоны)
class Client : public Persona {
public:
    string passportSeries;
    string idNumber;
    string mobilePhone;

    Client(string n, string s, string passport, string id, string phone)
        : Persona(n, s), passportSeries(passport), idNumber(id), mobilePhone(phone) {}

    void Pay(double amount) const {
        cout << "Клиент " << getFullName() << " оплатил сумму: " << amount << " руб.\n";
    }
};

// 4. Класс Ремонт

class Repair {
public:
    string damageDescription;
    double repairCost;
    bool isPaid;

    Repair(string damage, double cost) 
        : damageDescription(damage), repairCost(cost), isPaid(false) {}

    void PayForRepair() {
        isPaid = true;
        cout << "Счет за ремонт на сумму " << repairCost << " руб. успешно оплачен.\n";
    }
};

// 5. Класс Аренда (связывает Клиента и Машину)

class Rent {
public:
    Client* client; 
    Car* car;       
    int rentDays;
    double totalCost;

    Rent(Client* c, Car* cr, int days) 
        : client(c), car(cr), rentDays(days), totalCost(0.0) {}

    void CalculateCost() {
        int hoursPerDay = 8; // 8 рабочих часов в день
        totalCost = car->pricePerHour * hoursPerDay * rentDays;
    }

    void PrintRentInfo() {
        CalculateCost();
        cout << "Договор аренды: Клиент " << client->getFullName() 
             << " взял " << car->getCarInfo() << " на " << rentDays << " дн.\n";
        cout << "Общая стоимость аренды: " << totalCost << " руб.\n";
    }
};

// 6. Класс Администратор (наследник Персоны)
class Administrator : public Persona {
public:
    Administrator(string n, string s) : Persona(n, s) {}

    void RegisterReturn(const Rent& rent) const {
        cout << "Администратор " << getFullName() << " зарегистрировал возврат автомобиля ("
             << rent.car->getCarInfo() << ").\n";
    }

    void RegisterDamage(const Repair& repair) const {
        cout << "Администратор " << getFullName() << " зарегистрировал повреждение: " 
             << repair.damageDescription << "\n";
    }
};


int main() {
    
}