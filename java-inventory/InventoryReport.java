import java.nio.file.Files;
import java.nio.file.Path;
import java.util.TreeMap;

public class InventoryReport {
    public static void main(String[] args) throws Exception {
        if (args.length != 1) {
            System.err.println("Usage: java InventoryReport.java <movements.tsv>");
            System.exit(2);
        }
        var stock = new TreeMap<String, Long>();
        try (var reader = Files.newBufferedReader(Path.of(args[0]))) {
            String line;
            int row = 0;
            while ((line = reader.readLine()) != null) {
                row++;
                if (line.isBlank()) continue;
                var columns = line.split("\\t", -1);
                if (columns.length != 2 || !columns[0].matches("[A-Za-z0-9_-]+")) {
                    throw new IllegalArgumentException("Invalid SKU or columns on line " + row);
                }
                String sku = columns[0];
                long quantity;
                try {
                    long change = Long.parseLong(columns[1]);
                    quantity = Math.addExact(stock.getOrDefault(sku, 0L), change);
                } catch (NumberFormatException | ArithmeticException error) {
                    throw new IllegalArgumentException("Invalid quantity on line " + row, error);
                }
                if (quantity < 0) {
                    throw new IllegalArgumentException("Insufficient stock on line " + row);
                }
                stock.put(sku, quantity);
            }
        }
        System.out.println("sku\tquantity");
        stock.forEach((sku, quantity) -> System.out.println(sku + "\t" + quantity));
    }
}
