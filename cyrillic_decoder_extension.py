# -*- coding: utf-8 -*-
# BurpSuite Extension: Pretty JSON Decoder

from burp import IBurpExtender, IMessageEditorTabFactory, IMessageEditorTab
import json

class BurpExtender(IBurpExtender, IMessageEditorTabFactory):
    def registerExtenderCallbacks(self, callbacks):
        self._callbacks = callbacks
        self._helpers = callbacks.getHelpers()
        callbacks.setExtensionName("Pretty JSON Decoder")
        callbacks.registerMessageEditorTabFactory(self)
        return

    def createNewInstance(self, controller, editable):
        return PrettyJsonTab(self._callbacks, self._helpers, controller, editable)


class PrettyJsonTab(IMessageEditorTab):
    def __init__(self, callbacks, helpers, controller, editable):
        self._helpers = helpers
        self._txtInput = callbacks.createTextEditor()
        self._txtInput.setEditable(False)
        self._controller = controller
        self._editable = editable
        self._content = None

    def getTabCaption(self):
        return "Pretty JSON"

    def getUiComponent(self):
        return self._txtInput.getComponent()

    def isEnabled(self, content, isRequest):
        try:
            analyzed = self._helpers.analyzeResponse(content)
            body = content[analyzed.getBodyOffset():].tostring()
            if body.strip().startswith("{") or body.strip().startswith("["):
                return True
            return False
        except:
            return False

    def setMessage(self, content, isRequest):
        if content is None:
            self._txtInput.setText(None)
            self._content = None
            return

        try:
            analyzed = self._helpers.analyzeResponse(content)
            body = content[analyzed.getBodyOffset():].tostring()

            # JSON decode
            data = json.loads(body)

            # Pretty-print + Unicode decode
            pretty = json.dumps(data, ensure_ascii=False, indent=2)

            self._txtInput.setText(pretty.encode("utf-8"))
        except:
            self._txtInput.setText("Invalid JSON or decode error".encode("utf-8"))

        self._content = content
        return

    def getMessage(self):
        return self._content

    def isModified(self):
        return False

    def getSelectedData(self):
        return self._txtInput.getSelectedText()
