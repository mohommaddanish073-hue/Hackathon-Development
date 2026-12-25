"""Service layer for the CLARUS analysis pipeline.

Pipeline modules (preprocessing, rule checks, validation, question and brief
builders) are added in later phases. Services must not read HTTP request
objects or render templates. This app has no public URLs.
"""
