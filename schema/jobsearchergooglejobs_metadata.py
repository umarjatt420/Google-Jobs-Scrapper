SOURCE_NAME = "JobSearchGoogleJobs"

SITE_URL_DAY = ('https://www.google.com/search?q={job_title}+remote+jobs+in+{location}&client=firefox-b-e&sca_esv='
                '87473f56703eda8f&channel=entpr&udm=8&biw=1366&bih=651&tbs=qdr%3Ad&sxsrf='
                'AE3TifO_ZInhko1YE4mdUEQOOAZIgD7HsA%3A1755754958281&ei=zrGmaOP7EMSB9u8P8fiygA8&ved='
                '0ahUKEwjjmuf0mJuPAxXEgP0HHXG8DPAQ4dUDCBE&uact=5&oq={job_title}+remote+jobs+in+{location}&'
                'gs_lp=EhVnd3Mtd2l6LW1vZGVsZXNzLWpvYnMiIENSTSByZW1vdGUgam9icyBpbiBVbml0ZWQgU3RhdGVzMgUQIRigAUihG1D'
                '-BVj-BXADeAGQAQCYAZwCoAGcAqoBAzItMbgBA8gBAPgBAvgBAZgCBKAC7ALCAgoQABiwAxjWBBhHmAMAiAYBkAYIkgcFMy4'
                'wLjGgB4sCsgcDMi0xuAelAsIHBzItMS4yLjHIBzM&sclient=gws-wiz-modeless-jobs&jbr=sep:0')


LOCATIONS=[
    #'United+States',
    'United+Kingdom'
]

NON_TECHNICAL_JOB_TITLES = [

"SEO+Specialist","SEO+Manager","SEO+Analyst","Search+Engine+Optimisation+Expert",
"Digital+Marketing+Specialist","Digital+Marketing+Manager","Digital+Marketer","Marketing+Specialist","Marketing+Manager","Growth+Marketing+Manager","Content+Marketing+Specialist",
"Paid+Advertising+Manager","Media+Buyer","Digital+Media+Manager","Paid+Media+Specialist","Google+Ads+Expert","PPC+Specialist","Paid+Search+Manager",
"Social+Media+Manager","Social+Media+Specialist","Social+Media+Coordinator","Social+Media+Assistant","Content+Marketing+Assistant","Content+Marketing+Associate",
"Copywriter","Junior+Content+Writer","Content+Writer","Content+Marketing+Manager",
"Email+Marketing+Coordinator","Email+Marketing+Specialist","Marketing+Operations+Manager","Marketing+Coordinator","Marketing+Project+Manager",
"Virtual+Assistant","Executive+Virtual+Assistant","Virtual+Admin+Coordinator","Remote+Support+Assistant","Administrative+Assistant","Personal+Assistant","Operations+Coordinator","Customer+Success+Manager","Human+Resources+Coordinator","Marketing+Assistant",
"Customer+Success+Manager","Customer+Service+Representative","Client+Services+Associate","Customer+Support+Specialist",
"Sales+Development+Representative","Account+Manager","Business+Development+Representative","Cold+Outreach+Specialist","Virtual+Sales+Assistant","Sales+Assistant",
"Market+Research+Analyst","Research+Marketing+Manager","Marketing+Analytics+Assistant","Digital+Marketing+Analytics+Assistant",
"Customer+Success+Manager","Customer+Success+Specialist","Customer+Retention+Manager","Client+Success+Lead","Customer+Success+Executive",
"Sales+Development+Representative+(SDR)","Business+Development+Representative+(BDR)","Outbound+Sales+Representative","Sales+Assistant",
"Social+Media+Manager","Social+Media+Coordinator","Social+Media+Strategist","Social+Media+Marketing+Specialist","Content+Manager","Community+Manager",
"Google+Ads+Specialist","PPC+Specialist","Paid+Search+Expert","Paid+Ads+Manager","Google+Ads+Campaign+Manager","SEM+Specialist",
"Email+Marketing+Specialist","Email+Campaign+Manager","Marketing+Automation+Specialist","Email+Outreach+Manager","Email+Marketing+Coordinator",
"Marketing+Strategist","Growth+Marketing+Manager","Marketing+Director","Brand+Marketing+Manager","Product+Marketing+Manager","Marketing+Executive",
"E-commerce+Marketing+Manager","E-commerce+Specialist","Digital+Retail+Marketing","Shopify+Marketing+Specialist","Online+Store+Manager",
"Event+Marketing+Manager","Event+Coordinator","Virtual+Event+Specialist","Online+Event+Marketing+Manager","Brand+Event+Manager",
"Influencer+Marketing+Manager","Partnership+Marketing+Manager","Affiliate+Marketing+Manager","Influencer+Relations+Specialist",
"Lead+Generation+Specialist","Lead+Nurturing+Manager","Outreach+Coordinator","Business+Development+Lead","Sales+Outreach+Specialist",
"Marketing+Automation+Specialist","CRM+Specialist","HubSpot+Expert","Pardot+Specialist","Marketo+Expert","Marketing+Operations+Manager",
"Content+Writer","Copywriter","Content+Strategist","Copy+Editor","Blog+Writer","Article+Writer","Website+Content+Specialist",
"Customer+Support+Specialist","Client+Support+Representative","Customer+Care+Associate","Customer+Helpdesk","Online+Support+Representative",
"Remote+Project+Manager","Virtual+Project+Coordinator","Remote+Program+Manager","Digital+Project+Manager","Freelance+Project+Manager",
"Marketing+Analyst","Marketing+Research+Analyst","Digital+Marketing+Data+Analyst","Marketing+Insight+Specialist","Marketing+Strategy+Analyst",
"Product+Marketing+Manager","Product+Marketing+Specialist","Product+Marketing+Coordinator","Product+Marketing+Lead","Product+Manager",
"E-commerce+Operations+Manager","E-commerce+Operations+Specialist","Online+Store+Manager","E-commerce+Logistics+Specialist",
"Brand+Manager","Brand+Marketing+Specialist","Brand+Strategist","Brand+Development+Manager","Product+Branding+Specialist",
'GoHighLevel+Specialist','GoHighLevel+Automation+Expert','GHL+CRM+Consultant','GoHighLevel+Marketing+Automation+Expert',
'GoHighLevel+Account+Manager','GoHighLevel+Integration+Specialist','GoHighLevel+Support+Specialist','GHL+Sales+and+Marketing+Automation+Specialist',
'n8n+Automation+Expert','Zapier+Automation+Expert','Automation+Expert','Workflow+Automation+Engineer','Automation+Solutions+Architect',
'Automation+Developer','RPA+Specialist','Process+Automation+Consultant','Integration+and+Automation+Specialist','Marketing+Automation+Specialist','Sales+Automation+Expert',

]

TECHNICAL_JOBS_TITLES=[

 'React+Native+Developer',
 'Senior+React+Native+Developer',
 'Lead+React+Native+Developer',
 'Mobile+Application+Developer',
 'Mobile+Engineer',
 'Frontend+Developer+(React+Native)',
 'Cross-Platform+Mobile+Developer',
 'Mobile+Software+Engineer',
 'React+Developer',
 'Senior+Mobile+Engineer',
 'Full+Stack+Developer',
 'Senior+Full+Stack+Developer',
 'Lead+Full+Stack+Engineer',
 'Python+Software+Engineer',
 'Javascript+Software+Engineer',
 'Python+Backend+Engineer',
 'Django+Backend+Engineer',
 'FASTAPI+Backend+Engineer',
 'Principal+Software+Engineer',
 'Engineering+Lead',
 'Python+Developer',
 'Django+Developer',
 'Django+Engineer',
 'FastAPI+Engineer',
 'Cloud+Engineer',
 'DevOps+Engineer',
 'AI+Engineer',
 'AI+Research+Engineer',
 'Machine+Learning+Engineer',
 'LLM+Engineer',
 'Generative+AI+Engineer',
 'Applied+Scientist',
 'AI+Software+Engineer',

 'AI+Research+Scientist',
 'Machine+Learning+Research+Scientist',
 'Neuromorphic+Computing+Scientist',
 'Spiking+Neural+Networks+Researcher',
 'Computer+Vision+Research+Scientist',
 'Robotics+Research+Scientist',
 'Applied+Scientist',
 'Deep+Learning+Research+Scientist',
 'Cognitive+Systems+Researcher',
 'Human-Robot+Interaction+Research',
 'Robotics+Engineer',
 'Robotics+Engineer',
 'Computer+Vision',
 'Robotics+Software+Engineer',
 'Perception+Engineer',
 'Autonomous+Systems+Engineer',
 'Human-Robot+Interaction+Engineer',
 'Robotics+Control+Engineer',
 'Computer+Vision+Engineer',
 'AI/ML+Engineer',
 'Deep+Learning+Engineer',
 'Embedded+AI+Engineer',
 'Edge+AI+Engineer',
 'Autonomous+Vehicle+Engineer',
 'Robotics+Systems+Engineer',
 'Neuromorphic+Hardware',
 'Brain-Inspired+AI',
 'Event-Based+Vision',
 'DVS+Cameras',
 'Edge+AI',
 'Embedded+AI+Systems',
 'Adaptive+Robotics',
 'Autonomous+Vehicles',
 'Mobility+AI',
 'Trustworthy+AI',
 'Responsible+AI',
 'Human-Centered+AI',
 'Low-Power+AI',
 'Energy-Efficient+AI',
 'AI+for+Industrial+Automation',
 'Machine+Learning+Engineer',
 'Computer+Vision+Engineer',
 'Research+Scientist',
 'Data+Analyst',
 'Quantitative+Researcher',
 'Research+Data+Scientist',
 'AI+ML+Research+Engineer',
 'Deep+Learning+Engineer',
 'Autonomous+Systems',
 'Robotics+Data+Scientist'

]

MONTH = {
    '01':'January',
    '02':'February',
    '03':'March',
    '04':'April',
    '05':'May',
    '06':'June',
    '07':'July',
    '08':'August',
    '09':'September',
    '10':'October',
    '11':'November',
    '12':'December'
}



