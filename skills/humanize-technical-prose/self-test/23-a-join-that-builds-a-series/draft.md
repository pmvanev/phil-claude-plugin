# Importing the nightly orders

The importer opens the export file. It checks each row against the schema. It writes the valid rows to the orders table.

A row names a customer, a product and a quantity.
A row ships by post, courier or pickup.
Rows that fail the schema go to a review folder, a daily report, and an alert for the on-call engineer.
Apart from the orders table, the importer reads and writes no other table.

Before the first row, the importer logs `fields: customer, product and quantity`.
An older runbook said "open, check and write the file", and new staff skipped the review folder.

Three jobs depend on the import: billing, which charges the orders; shipping, which books the couriers; and reporting, which totals the day.
