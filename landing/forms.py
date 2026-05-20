from django import forms

from .models import Review


class ReviewForm(forms.ModelForm):
	class Meta:
		model = Review
		fields = ['name', 'title', 'copy', 'rating']
		widgets = {
			'name': forms.TextInput(attrs={'placeholder': 'e.g. David L.', 'class': 'w-full rounded-2xl border border-[#eadfce] bg-white px-4 py-3 text-sm outline-none ring-0 focus:border-[#c79a46]'}),
			'title': forms.TextInput(attrs={'placeholder': 'e.g. Worked flawlessly, got my free spoon!', 'class': 'w-full rounded-2xl border border-[#eadfce] bg-white px-4 py-3 text-sm outline-none ring-0 focus:border-[#c79a46]'}),
			'copy': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Share how much you saved or what you think of the coffee...', 'class': 'w-full rounded-2xl border border-[#eadfce] bg-white px-4 py-3 text-sm outline-none ring-0 focus:border-[#c79a46]'}),
			'rating': forms.Select(attrs={'class': 'w-full rounded-2xl border border-[#eadfce] bg-white px-4 py-3 text-sm outline-none ring-0 focus:border-[#c79a46]'}),
		}