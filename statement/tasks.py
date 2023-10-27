
from statement.models import FileUpload,Transaction,Bank
from django.conf import settings
from statement.parser.Hdfc import Hdfc
from statement.parser.Maharashtra import Maharashtra
import os
from pathlib import Path
import traceback




def parseStatement(*args):
    print(args)
    file = args[0][1:]
    filepath = os.path.join(Path(__file__).resolve().parent.parent,file)

    bank = args[1]
    bank_obj = Bank.objects.get(name=bank[0])
    stat_bank_upl_obj = FileUpload.objects.get(file_id=args[2])
    print(bank,filepath,stat_bank_upl_obj)
    try:
        instance = eval(bank[0])(filepath)
        rows_statements = instance.parse_statement(bank_obj,stat_bank_upl_obj)
        msg = Transaction.objects.bulk_create(rows_statements)
        print(msg)
    except Exception as e:
        print(traceback.format_exc())
    return "Done"