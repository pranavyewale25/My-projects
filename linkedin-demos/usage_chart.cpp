#include <iostream>
#include <array>

int main() {
    constexpr std::array labels{"Mon", "Tue", "Wed", "Thu", "Fri"};
    constexpr std::array totals{12, 8, 17, 14, 10};
    std::cout << "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 420 230' role='img' aria-labelledby='title desc'>"
              << "<title id='title'>Sample daily reservations</title>"
              << "<desc id='desc'>Monday 12, Tuesday 8, Wednesday 17, Thursday 14, Friday 10.</desc>"
              << "<rect width='420' height='230' fill='white'/>"
              << "<path d='M25 195H400' stroke='#334155'/>";
    for (std::size_t i = 0; i < labels.size(); ++i) {
        const int x = 40 + static_cast<int>(i) * 74;
        const int height = totals[i] * 9;
        const int y = 195 - height;
        std::cout << "<rect x='" << x << "' y='" << y << "' width='44' height='" << height << "' fill='#155e75'/>"
                  << "<text x='" << x + 22 << "' y='" << y - 5 << "' text-anchor='middle'>" << totals[i] << "</text>"
                  << "<text x='" << x + 22 << "' y='216' text-anchor='middle'>" << labels[i] << "</text>";
    }
    std::cout << "</svg>\n";
}
