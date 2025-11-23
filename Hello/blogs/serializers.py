from rest_framework import serializers
from .models import blog, comments
#from employee.models import employees

class blogSerializers(serializers.ModelSerializer):
    class Meta:
        model = blog
        fields = "__all__"

class commentsSerializers(serializers.ModelSerializer):
    class Meta:
        model = comments
        fields = "__all__"
        # serializers is actiually just managing crud functions for models!