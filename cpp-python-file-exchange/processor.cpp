#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>

int main() {
    std::ifstream input("tasks.txt");
    if (!input) {
        std::cerr << "Ошибка: не удалось открыть tasks.txt\n";
        return 1;
    }

    std::ofstream output("answers.txt");
    if (!output) {
        std::cerr << "Ошибка: не удалось создать answers.txt\n";
        return 1;
    }

    std::string line;
    int line_number = 0;
    output << std::setprecision(12);

    while (std::getline(input, line)) {
        if (line.empty()) continue;
        ++line_number;

        std::istringstream parser(line);
        std::string operation;
        double a, b;

        if (!(parser >> operation >> a >> b)) {
            output << "ERROR: Некорректная строка " << line_number << '\n';
            continue;
        }

        double result = 0;
        if (operation == "ADD") {
            result = a + b;
        } else if (operation == "SUB") {
            result = a - b;
        } else if (operation == "MUL") {
            result = a * b;
        } else if (operation == "DIV") {
            if (b == 0) {
                output << "ERROR: Деление на ноль\n";
                continue;
            }
            result = a / b;
        } else if (operation == "POW") {
            result = std::pow(a, b);
        } else {
            output << "ERROR: Неизвестная операция " << operation << '\n';
            continue;
        }

        output << result << '\n';
        std::cout << line << " = " << result << '\n';
    }

    std::cout << "Ответы записаны в answers.txt\n";
    return 0;
}
