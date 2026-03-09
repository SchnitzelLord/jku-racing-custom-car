from parser import Parser
from template_copier import Template

def main():
    template = Template()
    parser = Parser()
    template.copy_car_template_to_output()
    data = parser.parse_car_data()
    data.write_car_data(parser.output)

if __name__ == "__main__":
    main()