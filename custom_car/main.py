from parser import Parser
from template_copier import Template
from writer import write_data


def main():
    template = Template()
    parser = Parser()
    template.copy_car_template_to_output()
    data = parser.parse_car_data()
    write_data(data)

if __name__ == "__main__":
    main()