# -*- coding: utf-8 -*-

import os
import scrapy
import re


class GooglePlayExtractor(scrapy.Spider):
    name = 'GooglePlayExtractor'

    def start_requests(self):
        url = ''
        tag = getattr(self, 'url', None)
        if tag is not None:
            url = tag
        yield scrapy.Request(url, self.parse)

    def parse(self, response):
        description = response.xpath('//div[@data-g-id="description"]//text()').extract()
        print(' '.join(description).strip())

