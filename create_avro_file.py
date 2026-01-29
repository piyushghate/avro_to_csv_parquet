from fastavro import writer, parse_schema
import json

# Load schema
with open("user_events.avsc") as f:
    schema = json.load(f)

parsed_schema = parse_schema(schema)

# Load data
with open("user_events.json") as f:
    records = json.load(f)

# Write Avro file
with open("user_events.avro", "wb") as out:
    writer(out, parsed_schema, records)

print("Avro file created: user_events.avro")
