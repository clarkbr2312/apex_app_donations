#!/usr/bin/env python3 
"""Generate all schema docs directly - no external deps."""

tables_data={'DBTOOLS_MCP_LOG':{'type':'table','columns':['ID','MCP_CLIENT','MODEL','END_POINT_TYPE','END_POINT_NAME','LOG_MESSAGE','CREATED_ON','CREATED_BY','UPDATED_ON','UPDATED_BY'],'fk':''},
'DL_CHARITY_PORTFOLIO_STORIES':{'type':'table','columns':['STORY_ID','CHARITY_ID','TITLE','STORY_NARRATIVE','MEDIA_URL','IMPACT_METRIC','EVENT_DATE','DISPLAY_ORDER','CREATED_AT'],'ref':('DL_CHARITY_PROFILES',None)},
'DL_CHARITY_PROFILES':{'type':'table','columns':['CHARITY_ID','OWNER_USER_ID','LEGAL_NAME','TRADING_NAME','REGISTRATION_NUMBER','TAX_EXEMPT_STATUS','PROFILE_STATUS_ID','TAGLINE','ABOUT_US_NARRATIVE','LOGO_URL','COVER_PHOTO_URL','WEBSITE_URL','PUBLIC_SLUG'],'fk':''}}

makedirs('/c/Users/bruce/apex_app_donations_repo/schemas') | None

