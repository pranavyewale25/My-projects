import java.time.LocalDate;
import java.util.HashMap;
import java.util.Map;
import java.util.Scanner;

public class BookingDemo {
    private record Slot(int unit, LocalDate date) {}

    public static void main(String[] args) {
        if (args.length != 1 || !(args[0].equals("hotel") || args[0].equals("railway"))) {
            System.err.println("Usage: java BookingDemo.java hotel|railway");
            System.exit(2);
        }
        boolean hotel = args[0].equals("hotel");
        int capacity = hotel ? 8 : 20;
        Map<Slot, String> bookings = new HashMap<>();
        System.out.println("Demo " + args[0] + " reservations (in memory)");
        System.out.println("Commands: book DATE UNIT NAME, cancel DATE UNIT, list DATE, quit");
        System.out.println("DATE uses YYYY-MM-DD. UNIT is a " + (hotel ? "room" : "seat") + " from 1 to " + capacity);
        try (Scanner input = new Scanner(System.in)) {
            while (input.hasNextLine()) {
                String[] parts = input.nextLine().strip().split("\\s+", 4);
                if (parts[0].equals("quit")) return;
                try {
                    LocalDate date = LocalDate.parse(parts[1]);
                    switch (parts[0]) {
                        case "list" -> {
                            if (parts.length != 2) throw new IllegalArgumentException();
                            for (int unit = 1; unit <= capacity; unit++) {
                                System.out.printf("%d: %s%n", unit, bookings.getOrDefault(new Slot(unit, date), "available"));
                            }
                        }
                        case "book", "cancel" -> {
                            boolean book = parts[0].equals("book");
                            if (parts.length != (book ? 4 : 3)) throw new IllegalArgumentException();
                            int unit = Integer.parseInt(parts[2]);
                            if (unit < 1 || unit > capacity) throw new IllegalArgumentException();
                            Slot slot = new Slot(unit, date);
                            if (book) {
                                System.out.println(bookings.putIfAbsent(slot, parts[3]) == null ? "Booked" : "Already booked");
                            } else {
                                System.out.println(bookings.remove(slot) == null ? "No booking" : "Cancelled");
                            }
                        }
                        default -> throw new IllegalArgumentException();
                    }
                } catch (IllegalArgumentException | IndexOutOfBoundsException | java.time.DateTimeException error) {
                    System.out.println("Invalid command, date, or unit.");
                }
            }
        }
    }
}
