"""
logger använder sig av den äldre syntaxen för strängformatering
av bakåtkompatibilitetsskäl. Den fungerar som en f-sträng men det
är mycket noggrannare med att välja rätt datatyper.

# string = "Hej"
# integer = 12

# f_string = f"{string} {integer}" # moderna sättet med f string

# # %s = string
# # %i = integer
# old_style = "%s %i" % (string, integer)

# print(old_style)

"""

import logging
from pathlib import Path


# jag rekommenderar att man har en hårdkodad mapp på sin dator för sina loggar.
# kanske någonstans i home.
logs_folder = Path.home() / "logs"
# skapa om den inte finns, ignorera om den finns
logs_folder.mkdir(exist_ok=True)

# vi formaterar loggutskriften.
# asctime = timestamp
# levelname = severity level (info, warning etc)
# name = namnet på scriptet. Kan variera beroende på hur det körs. Se rad 53-54
# funcName = namnet på eventuell funktion som kallas på
# lineno = radnumret där loggraden finns
# message = ditt eget meddelande i loggern

formatter = (
    "%(asctime)s - %(levelname)s - %(name)s - %(funcName)s:%(lineno)d %(message)s"
)

# för enkel loggning räcker det med en basicConfig
# rotatingConfig finns också om man vill lägga till filrotation
logging.basicConfig(
    filename=logs_folder
    / f"{Path(__file__).stem}.log",  # filnamnet blir nu namnet på scriptet minus filändelsen
    level=logging.WARNING,  # vi sätter lägstanivån på vår logger. Allt under denna nivå ignoreras
    format=formatter,  # sätter formateringen som vi specificerade ovan
)


# __name__ är en inbyggd Python-variabel som automatiskt sätts till modulens namn vid körning.

# Om filen körs direkt blir __name__ = "__main__"
# Om filen importeras av ett annat script blir __name__ = filnamnet, t.ex. "my_logger"
logger = logging.getLogger(__name__)

try:
    print("Hej i terminalen!")  # syns inte i loggen alls

    logger.debug("Syns jag?")
    logger.info("Hej i loggen!")  # info = severity level
    logger.warning("Higher severity level")

    1 / 0  # Finns endast för att trigga ett fel
except ZeroDivisionError as e:
    logger.exception(
        e
    )  # vi loggar både stack trace mha exception samt felmeddelandet med e
except Exception as e:
    logger.exception(e)
