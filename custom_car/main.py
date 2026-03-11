from parser import Parser
from template_copier import Template
from file_management import INPUT_DIR, OUTPUT_DIR

def main():
    template = Template(output=OUTPUT_DIR)
    template.copy_car_template_to_output()
    parser = Parser(INPUT_DIR, OUTPUT_DIR)
    data = parser.parse_car_data()
    data.write_car_data(template.output)

if __name__ == "__main__":
    main()