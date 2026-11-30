from typing import List, Optional
from pydantic_extra_types.phone_numbers import PhoneNumber
from pydantic import BaseModel,EmailStr, Field, field_validator
from datetime import datetime, date

MIN_SIGNUP_AGE = 18

class UserBase(BaseModel):
    username: str
    email: EmailStr | None = Field(default=None)
    password: str = Field(min_length=8, max_length=100)
    phone_number: PhoneNumber
    date_of_birth: date

    # Phone keyboards add a space after a word picked from the suggestions:
    # "sofia " would become a username nobody can log in with, and an email
    # with a space is refused. Spaces around them never mean anything.
    @field_validator("username", "email", mode="before")
    @classmethod
    def strip_spaces(cls, value):
        return value.strip() if isinstance(value, str) else value

    @field_validator("username")
    @classmethod
    def username_not_empty(cls, value: str) -> str:
        if not value:
            raise ValueError("Please enter a username")
        return value

    @field_validator("date_of_birth")
    @classmethod
    def must_be_adult(cls, value: date) -> date:
        today = date.today()
        age = today.year - value.year - ((today.month, today.day) < (value.month, value.day))
        if age < MIN_SIGNUP_AGE:
            raise ValueError(f"You must be at least {MIN_SIGNUP_AGE} years old to sign up")
        return value

class User(BaseModel):
    username:str
    email:str
    class Config:
        orm_mode = True

class UserDisplay(BaseModel):
    username: str
    email: str
    access_token:str
    phone_number:str
    class Config:
        orm_mode = True

class PostBase(BaseModel):
    image_url: str
    image_type:str
    caption: str

class PostDisplay(BaseModel):
    id:int
    image_url:str
    image_type:str
    caption:str
    timestamp:datetime
    comments:List[Comment]
    user:User
    class Config:
        orm_mode = True

class UserAuth(BaseModel):
    id:int
    username:str
    email:str

class CommentBase(BaseModel):
    content:str
    post_id:int

class CommentDisplay(BaseModel):
    id:int
    username:str
    content:str
    post:PostDisplay
    timestamp:datetime
    class Config:
        orm_mode = True

class Comment(BaseModel):
    username:str
    content:str
    timestamp:datetime
    post_id:int
    class Config:
        orm_mode = True
class Post(BaseModel):
    id:int
    image_url:str
    caption:str
    image_type:str
    timestamp:datetime

class Profile(BaseModel):
    first_name: str

    bio:str

    age: str

    gender: str
    sexual_orientation: str

    city:Optional[str] = None
    country: Optional[str] = None


    languages: List[ProfileLanguage]



    height_cm: str

    occupation: str
    education: str

    smoking: str
    drinking: str
    exercise_frequency: str

    has_pets: str

    relationship_goal: str

    has_children: str
    wants_children: str

    personality_type: str



    photos: List[ProfilePhotoDisplay]

    created_at: datetime

class ProfilePhotoBase(BaseModel):
    image_url: str

class ProfilePhotoDisplay(BaseModel):
    id: int
    image_url: str
    profile: ProfileDisplayforPhoto

    class Config:
        orm_mode = True


class ProfilePhotoLean(BaseModel):
    """A photo inside a profile: just what the apps show."""
    id: int
    image_url: str

    class Config:
        orm_mode = True


class ConnectionUpdate(BaseModel):
    connection_type: str


class ProfileBase(BaseModel):
    bio: Optional[str] = None

    age: str = None

    gender: Optional[str] = None
    sexual_orientation: Optional[str] = None
    city:Optional[str] = None
    country: Optional[str] = None





    # Physical
    height_cm: Optional[str] = None

    # Professional
    occupation: Optional[str] = None
    education: Optional[str] = None

    # Lifestyle
    smoking: Optional[str] = None
    drinking: Optional[str] = None
    exercise_frequency: Optional[str] = None

    has_pets: Optional[str] = None

    # Relationship
    relationship_goal: Optional[str] = None
    first_date_preference: Optional[str] = None
    past_relationships_count: Optional[str] = None
    last_breakup_reason: Optional[str] = None


    has_children: Optional[str] = None
    wants_children: Optional[str] = None

    # Personality
    personality_type: Optional[str] = None

    # "dating", "language" or "both"; missing means "both".
    connection_type: Optional[str] = None

    # The phone's / browser's time zone (e.g. "Europe/Paris"): checked against
    # the countries Blossom isn't open to, never stored.
    timezone: Optional[str] = None



class ProfileBaseLanguage(BaseModel):
    language_name: str

class ProfileLanguageDisplay(BaseModel):
    profile_id: int
    language_name: str
    profile:ProfileDisplay
    class Config:
        orm_mode = True

class ProfileLanguage(BaseModel):
    language_name: str


class ProfileLearningLanguage(BaseModel):
    language_name: str


class ProfileLearningLanguageDisplay(BaseModel):
    profile_id: int
    language_name: str
    profile: ProfileDisplay

    class Config:
        orm_mode = True


class ProfileDisplay(BaseModel):
    id: int

    first_name: str

    bio: Optional[str]

    age: Optional[str]

    gender: Optional[str]
    sexual_orientation: Optional[str]

    city:Optional[str] = None
    country: Optional[str] = None

    languages: List[ProfileLanguage]
    learning_languages: List[ProfileLearningLanguage] = []



    height_cm: Optional[str]

    occupation: Optional[str]
    education: Optional[str]

    smoking: Optional[str]
    drinking: Optional[str]
    exercise_frequency: Optional[str]

    # Every answer may be empty: one missing value used to fail the whole
    # Browse / matches / Likes You list for everyone who'd see that profile.
    has_pets: Optional[str] = None

    relationship_goal: Optional[str]
    first_date_preference: Optional[str] = None
    past_relationships_count: Optional[str] = None
    last_breakup_reason: Optional[str] = None

    # Optional: language-exchange-only profiles skip the family questions.
    has_children: Optional[str] = None
    wants_children: Optional[str]

    personality_type: Optional[str]

    # "dating", "language" (language exchange) or "both".
    connection_type: Optional[str] = "both"

    # Just id + url. ProfilePhotoDisplay repeats the whole profile (bio
    # included) inside every photo, tripling the payload for nothing.
    photos: List[ProfilePhotoLean]

    created_at: Optional[datetime] = None
    # Browse only: this person already liked the viewer. Clients put them at
    # the front of the deck with a "Likes you" tag. False everywhere else.
    likes_you: bool = False
    # Own profile only (GET /profile): on a break, hidden from Browse.
    paused: bool = False
    # The ✓ badge: the selfie was checked by the Blossom team.
    verified: bool = False
    # No `user` here: it put every member's username and email into Browse /
    # Matches / Likes You responses (a privacy leak), and loading it cost one
    # extra database query per profile. No client uses it.
    class Config:
        orm_mode = True

class ProfileDisplayforPhoto(BaseModel):
    id: int

    first_name: str

    bio: Optional[str]

    age: Optional[str]
    city:Optional[str] = None
    country: Optional[str] = None
    gender: Optional[str]
    sexual_orientation: Optional[str]



    languages: List[ProfileLanguage]
    learning_languages: List[ProfileLearningLanguage] = []



    height_cm: Optional[str]

    occupation: Optional[str]
    education: Optional[str]

    smoking: Optional[str]
    drinking: Optional[str]
    exercise_frequency: Optional[str]

    has_pets: Optional[str] = None

    relationship_goal: Optional[str]
    first_date_preference: Optional[str] = None
    past_relationships_count: Optional[str] = None
    last_breakup_reason: Optional[str] = None

    # Language-exchange members skip the family questions.
    has_children: Optional[str] = None
    wants_children: Optional[str]

    personality_type: Optional[str]



    photos: List[ProfilePhotoDisplayWithoutProfile]

    created_at: Optional[datetime] = None
    user: User
    class Config:
        orm_mode = True

class ProfilePhotoDisplayWithoutProfile(BaseModel):
    profile_id: int
    image_url: str


    class Config:
        orm_mode = True


class ProfileLikeBase(BaseModel):
    liked_user_id: int

class ProfileLikeDisplay(BaseModel):
    id: int
    liker_profile_id: int
    liked_profile_id: int
    created_at: datetime

    class Config:
        orm_mode = True


class MatchDisplay(BaseModel):
    id: int
    user1_id: int
    user2_id: int
    matched_at: datetime

    class Config:
        orm_mode = True

class MessageCreate(BaseModel):
    content: str
    # Answering one message of the conversation (shown as a quote).
    reply_to_id: Optional[int] = None


class ReactionRequest(BaseModel):
    """A reaction to the other person's message; None takes it back."""
    emoji: Optional[str] = None

class OfferPublic(BaseModel):
    """A venue's promotion for couples, as anyone sees it on a date spot."""
    id: int
    title: str
    details: Optional[str] = None
    remaining: Optional[int] = None  # None = no limit
    ends_at: datetime  # UTC: open to new couples until then
    valid_hours: int  # how long a couple then has to use it


class VoucherBrief(BaseModel):
    """A couple's promotion code, as the chat shows it."""
    id: int
    code: str
    title: str
    details: Optional[str] = None
    created_at: datetime
    expires_at: datetime  # UTC
    used_at: Optional[datetime] = None
    status: str  # "active" | "used" | "expired"


class DateSpotSummary(BaseModel):
    """The slice of a date spot a chat invite card needs."""
    id: int
    name: str
    city: str
    country: str
    neighborhood: Optional[str] = None
    image_url: Optional[str] = None
    category: Optional[str] = None
    price: Optional[str] = None
    offer: Optional[OfferPublic] = None

    class Config:
        orm_mode = True

class MessageDisplay(BaseModel):
    id: int
    sender_profile_id: int
    content: str
    created_at: datetime
    # Present on "let's go here" invites; None for ordinary messages, or if
    # the spot has since been deleted.
    date_spot_id: Optional[int] = None
    date_spot: Optional[DateSpotSummary] = None
    # Invites: when the other person said "I'm in", and the couple's promotion
    # code if that got them one.
    accepted_at: Optional[datetime] = None
    voucher: Optional[VoucherBrief] = None
    # A photo sent in the chat.
    image_url: Optional[str] = None
    # Whether the other person has opened the chat since it arrived: "Seen"
    # under your last message.
    is_read: bool = False
    # The message this one answers, and the recipient's reaction (an emoji).
    reply_to_id: Optional[int] = None
    reaction: Optional[str] = None

    class Config:
        orm_mode = True


class ChatLive(BaseModel):
    """What an open chat polls every few seconds: the messages, and whether
    the other person is typing / when they were last on Blossom."""
    messages: list[MessageDisplay]
    typing: bool = False
    last_active_at: Optional[datetime] = None
    # Photos can be sent once both have written to each other.
    photos_allowed: bool = False


class ConversationDisplay(BaseModel):
    id: int
    messages: list[MessageDisplay]

    class Config:
        orm_mode = True

class VerifyOTPRequest(BaseModel):
    phone_number: PhoneNumber
    email:str
    otp: str

class BioUpdate(BaseModel):
    bio: str


class ProfileDetailsUpdate(BaseModel):
    """"Edit profile": the answers that can be completed or changed after
    sign-up. Only the fields sent change; "" or null clears one."""
    bio: Optional[str] = Field(default=None, max_length=2000)
    occupation: Optional[str] = Field(default=None, max_length=255)
    education: Optional[str] = Field(default=None, max_length=255)
    height_cm: Optional[str] = Field(default=None, max_length=50)
    personality_type: Optional[str] = Field(default=None, max_length=255)
    smoking: Optional[str] = Field(default=None, max_length=50)
    drinking: Optional[str] = Field(default=None, max_length=50)
    exercise_frequency: Optional[str] = Field(default=None, max_length=100)
    has_pets: Optional[str] = Field(default=None, max_length=50)
    relationship_goal: Optional[str] = Field(default=None, max_length=100)
    first_date_preference: Optional[str] = Field(default=None, max_length=100)
    past_relationships_count: Optional[str] = Field(default=None, max_length=50)
    last_breakup_reason: Optional[str] = Field(default=None, max_length=100)
    has_children: Optional[str] = Field(default=None, max_length=50)
    wants_children: Optional[str] = Field(default=None, max_length=50)
    # The whole list each time (replaces the old one).
    languages: Optional[List[str]] = Field(default=None, max_length=12)
    learning_languages: Optional[List[str]] = Field(default=None, max_length=12)

class DetectedLocation(BaseModel):
    """Where the phone is, as its own map service names it (approximate)."""
    country_code: str = Field(min_length=2, max_length=2)
    city: Optional[str] = Field(default=None, max_length=80)


class DetectedCoords(BaseModel):
    """Where the browser is: it only knows coordinates (never stored)."""
    lat: float
    lng: float


class ReportCreate(BaseModel):
    reported_profile_id: int
    reason: str = Field(min_length=1, max_length=1000)

class ForgotPasswordRequest(BaseModel):
    email: EmailStr

class ResetPasswordRequest(BaseModel):
    email: EmailStr
    otp: str
    new_password: str = Field(min_length=8, max_length=100)



class DateSpotAuthor(BaseModel):
    # id lets clients tell whether the viewer wrote the spot (to offer Edit).
    id: Optional[int] = None
    first_name: Optional[str] = None

    class Config:
        orm_mode = True


class DateSpotInvite(BaseModel):
    """Send a spot to a match as a chat message."""
    profile_id: int
    # Written in the sender's app language; the server falls back to English.
    content: Optional[str] = Field(default=None, max_length=500)


class PushTokenRegister(BaseModel):
    """A phone's Expo push token, sent by the app after login."""
    token: str = Field(min_length=10, max_length=255)
    # App language, so notifications arrive in it.
    language: Optional[str] = Field(default=None, max_length=8)


class PushTokenUnregister(BaseModel):
    token: str = Field(min_length=10, max_length=255)


class DateSpotInviteResult(BaseModel):
    conversation_id: int
    message: MessageDisplay


class DateSpotStatsUpdate(BaseModel):
    """Admin-set counters, e.g. to seed a venue's numbers."""
    view_count: Optional[int] = Field(default=None, ge=0)
    map_click_count: Optional[int] = Field(default=None, ge=0)


class DateSpotUpdate(BaseModel):
    """Partial edit: only the fields actually sent are applied (see
    model_fields_set in the router), so omitting a field leaves it alone."""
    name: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None
    neighborhood: Optional[str] = None
    description: Optional[str] = None
    map_url: Optional[str] = None
    category: Optional[str] = None
    price: Optional[str] = None
    best_for: Optional[List[str]] = None


class DateSpotDisplay(BaseModel):
    id: int
    name: str
    city: str
    country: str
    description: str
    image_url: Optional[str] = None
    map_url: Optional[str] = None
    category: Optional[str] = None
    neighborhood: Optional[str] = None
    price: Optional[str] = None
    best_for: List[str] = []
    view_count: int = 0
    map_click_count: int = 0
    created_at: Optional[datetime] = None
    profile: Optional[DateSpotAuthor] = None
    # The venue's current promotion for couples, if any.
    offer: Optional[OfferPublic] = None
    # A Blossom partner (venue or gifts): only admins may edit or delete it.
    partner: bool = False
    # "published", or "pending" for a member's suggestion waiting for an admin.
    status: Optional[str] = "published"
    wants_gift: bool = False
    # Its pin on the map; null = not located (yet).
    lat: Optional[float] = None
    lng: Optional[float] = None
    # ♡ by the person asking (always false for visitors).
    saved: bool = False
    # Social proof: how many saved it, upcoming events there, couples who
    # used its gift at the counter.
    save_count: int = 0
    events_count: int = 0
    couples_count: int = 0
    # Every photo URL (main first) - the cards show them in turn - and the
    # extra ones with their ids, to remove one when editing.
    photos: List[str] = []
    gallery: List[dict] = []

    # Stored as "First date,Casual"; clients get a proper list.
    @field_validator("best_for", mode="before")
    @classmethod
    def split_best_for(cls, value):
        if value is None:
            return []
        if isinstance(value, str):
            return [part.strip() for part in value.split(",") if part.strip()]
        return value

    class Config:
        orm_mode = True


# ---- Profiles an admin creates for a friend (see db_friend_profiles) --------
class FriendProfileCreate(BaseModel):
    first_name: str = Field(min_length=1, max_length=60)
    email: EmailStr
    date_of_birth: date
    # Language of the email the friend gets: en, fr, zh or ar.
    language: Optional[str] = None
    city: str
    country: str
    connection_type: Optional[str] = None
    bio: Optional[str] = Field(default=None, max_length=2000)
    age: Optional[str] = None
    gender: Optional[str] = None
    sexual_orientation: Optional[str] = None
    height_cm: Optional[str] = None
    occupation: Optional[str] = None
    education: Optional[str] = None
    smoking: Optional[str] = None
    drinking: Optional[str] = None
    exercise_frequency: Optional[str] = None
    has_pets: Optional[str] = None
    relationship_goal: Optional[str] = None
    first_date_preference: Optional[str] = None
    past_relationships_count: Optional[str] = None
    last_breakup_reason: Optional[str] = None
    has_children: Optional[str] = None
    wants_children: Optional[str] = None
    personality_type: Optional[str] = None
    languages: List[str] = []
    learning_languages: List[str] = []

    @field_validator("date_of_birth")
    @classmethod
    def must_be_adult(cls, value: date) -> date:
        today = date.today()
        age = today.year - value.year - ((today.month, today.day) < (value.month, value.day))
        if age < MIN_SIGNUP_AGE:
            raise ValueError(f"Your friend must be at least {MIN_SIGNUP_AGE} years old")
        if age > 120:
            raise ValueError("Please check the date of birth")
        return value


class FriendProfileSend(BaseModel):
    language: Optional[str] = None


class FriendProfileClaim(BaseModel):
    password: str = Field(min_length=8, max_length=100)
    # The friend ticked "I'm 18+ and I accept the terms and privacy policy".
    accept_terms: bool


class FeaturedSpot(BaseModel):
    """"Spot of the week": picked by an admin (with a note), or else the most
    saved spot of the last 7 days."""
    spot: DateSpotDisplay
    note: Optional[str] = None
    picked: bool = False


class FeatureSpotIn(BaseModel):
    note: Optional[str] = Field(default=None, max_length=300)
    days: int = Field(default=7, ge=1, le=31)


class PauseUpdate(BaseModel):
    """"Take a break": true hides the profile from Browse, false shows it again."""
    paused: bool
