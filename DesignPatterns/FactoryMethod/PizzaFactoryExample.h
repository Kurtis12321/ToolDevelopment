//
// Created by 30036965 on 17/01/2023.
//

#ifndef DESIGNPATTERNS_PIZZAFACTORYEXAMPLE_H
#define DESIGNPATTERNS_PIZZAFACTORYEXAMPLE_H

#include <iostream>

class Pizza
{
public:
    void Prepare();
    void Bake();
    void Box();

    virtual void AddToppings();
};

class PlainCheese : public Pizza {
public:
    void AddToppings() override;
};

class HamAndPineapple : public Pizza {
public:
    void AddToppings() override;
};

class PizzaFactory {
public:
    static Pizza* createPizza(std::string PizzaType);
};


#endif //DESIGNPATTERNS_PIZZAFACTORYEXAMPLE_H
