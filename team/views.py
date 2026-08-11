from django.views.generic import ListView
from .models import TeamMember

class TeamListView(ListView):
    model = TeamMember
    template_name = 'team/team_list.html'
    context_object_name = 'team_members'

    def get_queryset(self):
        return TeamMember.objects.all()
