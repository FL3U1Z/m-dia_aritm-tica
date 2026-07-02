from typing import Any, Dict, List
from src.drivers.interfaces.driver_handler_interface import (
    DriverHandlerInterface
)


class Calculator4:
    def __init__(self, driver_handler: DriverHandlerInterface) -> None:
        self.__driver_handler = driver_handler

    def calculate(self, request: Any) -> Dict:  # type: ignore
        body = request.json
        input_data = self.__validate_body(body)

        media = self.__calculate_media_ari(input_data)
        formated_response = self.__format_response(media)

        return formated_response

    def __validate_body(self, body: Dict) -> List[float]:
        if "numbers" not in body:
            raise Exception("body mal formatado!")

        input_data = body["numbers"]
        return input_data

    def __calculate_media_ari(self, numbers: List[float]) -> float:
        media = sum(numbers) / len(numbers)
        return media


    def __format_response(self, variance: float) -> Dict:
        return {
            "data": {
                "Calculator": 4,
                "value": variance,
                "Success": True,
            }
        }
