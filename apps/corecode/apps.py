from django.apps import AppConfig


class CorecodeConfig(AppConfig):
    name = "apps.corecode"

    def ready(self):
        import apps.corecode.signals
        import sys
        if "runserver" in sys.argv:
            print("\n==========================================")
            print("Zachary 的本地服务已启动，一切正常...")
            print("==========================================\n")
