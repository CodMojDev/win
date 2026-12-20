from typing import Callable, Any
from win.defbase import IInterface, IHasInit
import functools

class Priority:
    _PrivateMinPriority = 0xfafafa_abcdef_fafafa
    _PrivateMaxPriority = -0xbababa_abcabc_bababa
    Min = 0xffffffff
    One = 1
    Two = 2
    Three = 3
    Four = 4
    Five = 5
    Max = 0

class EventCallback:
    """
    Event callback with priority support.
    """
    
    def __init__(self, callback: Callable, priority: int = Priority.Min):
        self._unique_id = hash(callback.__code__.co_code)
        self._callback = callback
        self._priority = priority
        
    def __eq__(self, callback: 'EventCallback'):
        return self._unique_id == callback._unique_id and self._callback.__name__ == callback._callback.__name__
        
    def execute(self, *args, **kwargs) -> Any:
        """
        Execute the callback.
        """
        return self._callback(*args, **kwargs)

class MultiEvent:
    """
    Event with multiple callback subscribers.
    """
    
    _callbacks: list[EventCallback]
    _blocked: bool
    
    def __init__(self):
        self._callbacks = []
        self._blocked = False
    
    def _wrap_callback(self, callback: Callable | EventCallback) -> EventCallback:
        if isinstance(callback, EventCallback):
            return callback
        return EventCallback(callback)
    
    def __iadd__(self, callback):
        callback = self._wrap_callback(callback)
        self._callbacks.append(callback)
        self._callbacks = sorted(self._callbacks, key=lambda callback: callback._priority)
        return self
    
    def __isub__(self, callback):
        callback = self._wrap_callback(callback)
        self._callbacks.remove(callback)
        self._callbacks = sorted(self._callbacks, key=lambda callback: callback._priority)
        return self
    
    def empty(self) -> bool:
        """
        Check event is empty.
        """
        return not self._callbacks or self._blocked
    
    def execute(self, *args, **kwargs) -> tuple[Any, ...]:
        """
        Execute the event.
        """
        if self._blocked:
            return ()
        return tuple(callback.execute(*args, **kwargs) for callback in self._callbacks)
    
    def block(self):
        """
        Temporarily prevent the event callback subscribers from execution.
        """
        self._blocked = True
        
    def unblock(self):
        """
        Unblock the event.
        """
        self._blocked = False
        
    def clear(self):
        """
        Clear the event.
        """
        self._callbacks.clear()
    
    def subscribed(self, callback: EventCallback | Callable) -> bool:
        if not isinstance(callback, EventCallback):
            callback = EventCallback(callback)
        return callback in self._callbacks
        
class SingleEvent:
    """
    Event with single callback subscriber.
    """
    
    _callback: Callable
    _blocked: bool
    
    def __init__(self):
        self._callback = None
        self._blocked = False
    
    def set(self, callback: Callable):
        """
        Set the callback of a single event.
        """
        self._callback = callback
        
    def execute(self, *args, **kwargs) -> Any:
        """
        Execute the event.
        """
        if self._blocked or self._callback is None:
            return None
        return self._callback(*args, **kwargs)
    
    def block(self):
        """
        Temporarily prevent the event callback subscribers from execution.
        """
        self._blocked = True
        
    def unblock(self):
        """
        Unblock the event.
        """
        self._blocked = False
        
    def clear(self):
        """
        Clear the event.
        """
        self._callback = None
        
    def empty(self) -> bool:
        """
        Check event is empty.
        """
        return self._callback is None

    def subscribed(self, callback: Callable) -> bool:
        return self._callback == callback

class CompositeSingleEvent:
    """
    Composite event with single callback subscriber.
    """
    _callbacks: list[Callable]
    _blocked: bool
    
    def __init__(self):
        self._callbacks = []
        self._blocked = False
    
    def add(self, callback: Callable) -> int:
        """
        Add a callback to a composite single event.
        Pass returned value into `remove` method for delete a callback.
        """
        index = len(self._callbacks)
        self._callbacks.append(callback)
        return index
    
    def remove(self, index: int):
        """
        Remove a callback from a composite single event.
        Index must have been returned from `add` method.
        """
        self._callbacks.pop(index)
        
    def execute(self, *args, **kwargs) -> Any:
        """
        Execute the event.
        """
        if self._blocked or not self._callbacks:
            return None
        for callback in self._callbacks[:-1]:
            callback(*args, **kwargs)
        return self._callbacks[-1](*args, **kwargs)
    
    def block(self):
        """
        Temporarily prevent the event callback subscribers from execution.
        """
        self._blocked = True
        
    def unblock(self):
        """
        Unblock the event.
        """
        self._blocked = False
        
    def clear(self):
        """
        Clear the event.
        """
        self._callbacks.clear()
        
    def empty(self) -> bool:
        """
        Check event is empty.
        """
        return not not self._callbacks

class IPropertyChangedNotifySink(IInterface):
    on_property_changed: MultiEvent
    
    def __new__(cls, *args, **kwargs):
        x = super().__new__(cls)
        x.on_property_changed = MultiEvent()
        return x
    
def property_with_notify(f: Callable):
    @functools.wraps(f)
    def _property_with_notify(self: IPropertyChangedNotifySink, *args):
        result = f(self, *args)
        self.on_property_changed.execute(self, f.__name__)
        return result
    return _property_with_notify